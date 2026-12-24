#include "app/VRRenderLoop.hh"

#include <atomic>
#include <chrono>
#include <condition_variable>
#include <functional>
#include <iostream>
#include <memory>
#include <mutex>
#include <string>
#include <thread>
#include <vector>

#include "graphics/opengl/OpenGLBackend.hh"

namespace
{
class BlockingXR final : public vr::IXRDriver
{
public:
    bool Initialize() override
    {
        started.store(true);
        std::unique_lock<std::mutex> lock(mutex);
        condition.wait(lock, [this] { return released; });
        initialized.store(true);
        status = "OpenXR Runtime Ready";
        return true;
    }

    void Release()
    {
        {
            std::lock_guard<std::mutex> lock(mutex);
            released = true;
        }
        condition.notify_all();
    }

    void Shutdown() override { initialized.store(false); }
    bool IsInitialized() const override { return initialized.load(); }
    bool CreateSession() override
    {
        sessionThread = std::this_thread::get_id();
        hasSession = true;
        return true;
    }
    bool HasSession() const override { return hasSession; }
    bool IsSessionRunning() const override { return false; }
    bool PollEvents() override { return true; }
    bool RequestStop() override { hasSession = false; return true; }
    bool InspectViewConfiguration() override { return true; }
    bool CreateSwapchains() override { return true; }
    bool SwapchainsReady() const override { return false; }
    bool EyeResolution(uint32_t, uint32_t &, uint32_t &) const override
    {
        return false;
    }
    bool BeginFrame(vr::XRFrame &) override { return false; }
    const vr::core::InputFrame &Input() const override { return input; }
    bool EndFrame(const vr::FrameSubmission &) override { return false; }
    uint32_t SubmittedLayers() const override { return 0; }
    bool HasCopiedStereoFrame() const override { return false; }
    bool HasSubmittedProjectionLayer() const override { return false; }
    bool IsTrackingUnavailable() const override { return false; }
    bool Vibrate(unsigned int, float, float) override { return true; }
    void SetOverlayMode(vr::core::DashboardMode) override {}
    bool UpdateOverlayImage(const uint8_t *, uint32_t, uint32_t) override
    {
        return true;
    }
    std::string StatusMessage() const override { return status; }
    vr::XRDeviceInfo Device() const override { return {}; }

    std::atomic<bool> started{false};
    std::atomic<bool> initialized{false};
    bool hasSession = false;
    std::string status = "Not initialized";
    std::thread::id sessionThread;

private:
    std::mutex mutex;
    std::condition_variable condition;
    bool released = false;
    vr::core::InputFrame input;
};

bool WaitFor(const std::function<bool()> &predicate)
{
    const auto deadline = std::chrono::steady_clock::now() +
        std::chrono::seconds(2);
    while (std::chrono::steady_clock::now() < deadline)
    {
        if (predicate())
            return true;
        std::this_thread::sleep_for(std::chrono::milliseconds(2));
    }
    return predicate();
}

bool CheckInitializationDoesNotBlock()
{
    BlockingXR xr;
    vr::gazebo::GazeboScene scene;
    vr::graphics::OpenGLBackend graphics;
    vr::gazebo::GazeboCamera camera(scene, graphics);
    vr::gazebo::GazeboDriver simulator(scene, nullptr);
    vr::core::CoreEngine core;
    vr::config::Settings settings;
    vr::app::CommandQueue commands;
    std::vector<std::string> statuses;
    vr::app::VRRenderLoop loop(
        {xr, scene, simulator, camera, core, nullptr, settings}, commands,
        [&statuses](const std::string &status) { statuses.push_back(status); },
        [](const std::string &) {});

    commands.Push({vr::app::Command::Type::CheckRuntime, nullptr});
    const auto before = std::chrono::steady_clock::now();
    loop.RunFrame();
    const auto elapsed = std::chrono::steady_clock::now() - before;
    const bool started = WaitFor([&xr] { return xr.started.load(); });
    if (elapsed >= std::chrono::milliseconds(100) || !started)
    {
        xr.Release();
        return false;
    }

    xr.Release();
    if (!WaitFor([&loop]
    {
        loop.RunFrame();
        return loop.State() ==
            vr::app::PluginStateMachine::State::RuntimeChecked;
    }))
    {
        return false;
    }
    return !statuses.empty() &&
        statuses.back().find("OpenXR Runtime Ready") != std::string::npos;
}

bool StartDefersSessionUntilInitializationCompletes()
{
    BlockingXR xr;
    vr::gazebo::GazeboScene scene;
    vr::graphics::OpenGLBackend graphics;
    vr::gazebo::GazeboCamera camera(scene, graphics);
    vr::gazebo::GazeboDriver simulator(scene, nullptr);
    vr::core::CoreEngine core;
    vr::config::Settings settings;
    vr::app::CommandQueue commands;
    vr::app::VRRenderLoop loop(
        {xr, scene, simulator, camera, core, nullptr, settings}, commands,
        [](const std::string &) {}, [](const std::string &) {});

    commands.Push({vr::app::Command::Type::StartVR, nullptr});
    const auto before = std::chrono::steady_clock::now();
    loop.RunFrame();
    const auto elapsed = std::chrono::steady_clock::now() - before;
    const bool started = WaitFor([&xr] { return xr.started.load(); });
    if (elapsed >= std::chrono::milliseconds(100) || !started || xr.hasSession)
    {
        xr.Release();
        return false;
    }

    xr.Release();
    if (!WaitFor([&loop] {
            loop.RunFrame();
            return loop.State() ==
                vr::app::PluginStateMachine::State::SessionStarting;
        }))
        return false;
    return xr.hasSession && xr.sessionThread == std::this_thread::get_id();
}
}

int main()
{
    if (!CheckInitializationDoesNotBlock())
    {
        std::cerr << "CheckRuntime blocked the render loop or did not complete"
                  << std::endl;
        return 1;
    }
    if (!StartDefersSessionUntilInitializationCompletes())
    {
        std::cerr << "StartVR did not defer session creation to the render thread"
                  << std::endl;
        return 1;
    }
    std::cout << "OpenXR initialization stays off the render loop; session creation stays on it"
              << std::endl;
    return 0;
}
