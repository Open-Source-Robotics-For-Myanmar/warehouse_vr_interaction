#pragma once

#include <cstdint>
#include <memory>
#include <string>

#include "interfaces/IPlatform.hh"

namespace vr::platform
{
// Captures the Gazebo GUI's current GLX or EGL context for OpenXR. Wayland
// uses XR_MNDX_egl_enable; X11 keeps XR_KHR_opengl_enable / GLX.
class LinuxGraphicsContext : public IGraphicsContext
{
public:
    LinuxGraphicsContext();
    ~LinuxGraphicsContext() override;

    bool HasCurrentContext() const override;
    std::string Describe() const override;
    bool CaptureCurrent(std::string &error) override;
    void Release() override;
    bool IsCapturedContextCurrent() const override;
    std::string OpenXRGraphicsExtension() const override;
    const void *OpenXRGraphicsBinding() const override;
    void SetPresentWindow(std::uintptr_t window) override { window_ = window; }
    void DisableVsync() override;

private:
    struct Binding;
    std::unique_ptr<Binding> binding_;
    void *context_ = nullptr;
    bool eglContext_ = false;
    std::uintptr_t window_ = 0;
    bool vsyncReported_ = false;
};
}
