Verbose [GENERAL | xrEnumerateInstanceExtensionProperties | OpenXR-Loader] : Entering loader trampoline
Info [GENERAL |  | OpenXR-Loader] : RuntimeManifestFile::FindManifestFiles - using environment variable override runtime file /home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/openxr_wivrn.json
Info [GENERAL |  | OpenXR-Loader] : RuntimeManifestFile::CreateIfValid - attempting to load /home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/openxr_wivrn.json
Info [GENERAL | xrEnumerateInstanceExtensionProperties | OpenXR-Loader] : RuntimeInterface::LoadRuntime succeeded loading runtime defined in manifest file /home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/openxr_wivrn.json using interface version 1 and OpenXR API version 1.1
Verbose [GENERAL | xrEnumerateInstanceExtensionProperties | OpenXR-Loader] : Completed loader trampoline
Verbose [GENERAL | xrEnumerateInstanceExtensionProperties | OpenXR-Loader] : Entering loader trampoline
Verbose [GENERAL | xrEnumerateInstanceExtensionProperties | OpenXR-Loader] : Completed loader trampoline
Verbose [GENERAL | xrCreateInstance | OpenXR-Loader] : Entering loader trampoline
Verbose [GENERAL | xrCreateInstance | OpenXR-Loader] : Entering LoaderInstance::CreateInstance
Verbose [GENERAL | xrCreateInstance | OpenXR-Loader] : Entering loader terminator
LOG in xrCreateInstance: Instance created
	createInfo->applicationInfo.applicationName: GazeboOpenXR
	createInfo->applicationInfo.applicationVersion: 1
	createInfo->applicationInfo.engineName:
	createInfo->applicationInfo.engineVersion: 0
	createInfo->applicationInfo.apiVersion: 1.0.0
	appinfo.detected.engine.name: (null)
	appinfo.detected.engine.version: 0.0.0
	quirks.disable_vulkan_format_depth: false
	quirks.disable_vulkan_format_depth_stencil: false
	quirks.disable_quad_views: false
	quirks.no_validation_error_in_create_ref_space: true
	quirks.skip_end_session: false
	quirks.parallel_views: false
	quirks.no_texture_source_alpha: false
	quirks.ignore_invalid_swapchain_usage_bits: false
	quirks.ignore_invalid_layer_flags_bits: false

Verbose [GENERAL | xrCreateInstance | OpenXR-Loader] : Completed loader terminator
Info [GENERAL | xrCreateInstance | OpenXR-Loader] : LoaderInstance::CreateInstance succeeded with 0 layers enabled and runtime interface - created instance = 0x0000796360c48880
Verbose [GENERAL | xrCreateInstance | OpenXR-Loader] : Completed loader trampoline
LOG in xrGetSystem: Selected devices
	Head: 'WiVRn HMD'
	Eyes: '<none>'
	Left: 'WiVRn left hand interaction'
	Right: 'WiVRn right hand interaction'
	Gamepad: 'WiVRn Gamepad'
	Hand-Tracking Left (unobstructed): 'WiVRn left controller'
	Hand-Tracking Right (unobstructed): 'WiVRn right controller'
	Hand-Tracking Left (conforming): 'WiVRn left controller'
	Hand-Tracking Right (conforming): 'WiVRn right controller'
[XRDevice] system 'Meta Quest 3 on WiVRn' -> device profile 'meta_quest_touch' (model meta_quest_3)
[XRDevice] Expected meta_quest_3s but the runtime reports meta_quest_3
[XRInput] Action set ready for device profile 'meta_quest_touch' (12 inputs, profiles: /interaction_profiles/oculus/touch_controller /interaction_profiles/meta/touch_controller_plus)
[XRPlugin] Idle -> RuntimeChecked
[GazeboOpenXR] Runtime: WiVRn 'v26.11'
System: Meta Quest 3 on WiVRn
OpenGL Extension: Supported
Minimum OpenGL: 3.0
Maximum Tested OpenGL: 4.6
OpenXR Runtime Ready
Device profile: meta_quest_touch
[GazeboOpenXR] Requesting OpenXR session...
[XRPlugin] RuntimeChecked -> SessionStarting
[XRRuntime] GLX Context Ready
OpenGL Vendor: Intel
OpenGL Renderer: Mesa Intel(R) Graphics (RPL-P)
OpenGL Version: 4.6 (Compatibility Profile) Mesa 26.1.6-1pop0~1787580452~24.04~a5619ea
[XRInput] Action set attached, controller spaces ready
[XRRuntime] OpenXR Session Created Successfully
[XRRuntime] Session state: 1
[XRRuntime] Session state: 2
[XRRuntime] Session started
[XRRuntime] Supported display refresh rates: 72 80 90 120
[XRRuntime] 90 Hz refresh request accepted
[XRPlugin] SessionStarting -> Running
[XRRuntime] View count: 2
[XRRuntime] Eye 0 | Recommended: 2198x2302 | Maximum: 4396x4604 | Recommended samples: 1
[XRRuntime] Eye 1 | Recommended: 2198x2302 | Maximum: 4396x4604 | Recommended samples: 1
[XRRuntime] Supported OpenGL formats:
  0x805b
  0x881a
  0x8c43
  0x8058
  0x8cac
  0x81a5
  0x88f0
  0x8cad
[XRCamera] Gazebo Scene Ready
Rendering Engine: ogre2
Scene Name: scene
Root Visual: Available
[XRCamera] Stereo Cameras Created
Left: xr_left_eye
Right: xr_right_eye
Resolution: 1024 x 1024 left, 1024 x 1024 right
Eye poses: runtime supplied
[XRCamera] Starting coordinated stereo render
[XRCamera] Left texture ID: 49
[XRCamera] Right texture ID: 56
[XRCamera] Coordinated Stereo Render SUCCESS
[XRCamera] Left Eye | Texture: 49 | Size: 1024x1024 | Format: 0x8c43
[XRCamera] Right Eye | Texture: 56 | Size: 1024x1024 | Format: 0x8c43
[XRCamera] Stereo Textures Validated
[XRCamera] Framebuffer Blit SUCCESS
Stack trace (most recent call last) in thread 56146:
#31   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f4db673, in
#30   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f4da36a, in QThread::exec()
#29   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f6d6a7a, in QEventLoop::exec(QFlags<QEventLoop::ProcessEventsFlag>)
#28   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f735278, in QEventDispatcherGlib::processEvents(QFlags<QEventLoop::ProcessEventsFlag>)
#27   Object "/lib/x86_64-linux-gnu/libglib-2.0.so.0", at 0x79643e513ad2, in g_main_context_iteration
#26   Object "/lib/x86_64-linux-gnu/libglib-2.0.so.0", at 0x79643e573bf6, in
#25   Object "/lib/x86_64-linux-gnu/libglib-2.0.so.0", at 0x79643e514634, in
#24   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f735c0e, in
#23   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f6db94a, in QCoreApplicationPrivate::sendPostedEvents(QObject*, int, QThreadData*)
#22   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f6d8117, in QCoreApplication::notifyInternal2(QObject*, QEvent*)
#21   Object "/lib/x86_64-linux-gnu/libQt5Widgets.so.5", at 0x79643ed6bd44, in QApplicationPrivate::notify_helper(QObject*, QEvent*)
#20   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f706342, in QObject::event(QEvent*)
#19   Object "/opt/ros/jazzy/opt/gz_gui_vendor/lib/gz-gui-8/plugins/libMinimalScene.so", at 0x796420299d4b, in gz::gui::plugins::RenderThread::RenderNext(gz::gui::plugins::RenderSync*)
#18   Object "/opt/ros/jazzy/opt/gz_gui_vendor/lib/gz-gui-8/plugins/libMinimalScene.so", at 0x7964202ad506, in gz::gui::plugins::RenderThreadRhiOpenGL::RenderNext(gz::gui::plugins::RenderSync*)
#17   Object "/opt/ros/jazzy/opt/gz_gui_vendor/lib/gz-gui-8/plugins/libMinimalScene.so", at 0x79642029e2a7, in gz::gui::plugins::GzRenderer::Render(gz::gui::plugins::RenderSync*, gz::gui::plugins::RenderThreadRhi&)
#16   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f6d8117, in QCoreApplication::notifyInternal2(QObject*, QEvent*)
#15   Object "/lib/x86_64-linux-gnu/libQt5Widgets.so.5", at 0x79643ed6bd34, in QApplicationPrivate::notify_helper(QObject*, QEvent*)
#14   Object "/lib/x86_64-linux-gnu/libQt5Core.so.5", at 0x79643f6d7e81, in QCoreApplicationPrivate::sendThroughObjectEventFilters(QObject*, QEvent*)
#13   Object "openxr_ws/VRRobotics/build/libGazeboOpenXR.so", at 0x7963c5731fc4, in GazeboOpenXRPlugin::eventFilter(QObject*, QEvent*)
#12   Object "openxr_ws/VRRobotics/build/libGazeboOpenXR.so", at 0x7963c573a8f2, in vr::app::VRRenderLoop::RunSessionFrame(bool)
#11   Object "openxr_ws/VRRobotics/build/libGazeboOpenXR.so", at 0x7963c57be923, in vr::xr::XRSwapchain::Create(XrInstance_T*, unsigned long, XrSession_T*, float, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >&)
#10   Object "/lib/x86_64-linux-gnu/libopenxr_loader.so.1", at 0x7963c56d6063, in xrCreateSwapchain
#9    Object "/home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/../../../lib/wivrn/libopenxr_wivrn.so", at 0x7963bd48da04, in
#8    Object "/home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/../../../lib/wivrn/libopenxr_wivrn.so", at 0x7963bd4e2177, in
#7    Object "/home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/../../../lib/wivrn/libopenxr_wivrn.so", at 0x7963bd4c78fa, in
#6    Object "/home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/../../../lib/wivrn/libopenxr_wivrn.so", at 0x7963bd4f4720, in
#5    Object "/home/zyme/.local/share/flatpak/app/io.github.wivrn.wivrn/x86_64/stable/45e924fc5d37e6d38f7c181f8101135d0e8dba9c98c817c0389dd86d05ec8a56/files/share/openxr/1/../../../lib/wivrn/libopenxr_wivrn.so", at 0x7963bd4f4edc, in
#4    Object "/lib/x86_64-linux-gnu/libgallium-26.1.6-1pop0~1787580452~24.04~a5619ea.so", at 0x7964154ccaac, in
#3    Object "/lib/x86_64-linux-gnu/libgallium-26.1.6-1pop0~1787580452~24.04~a5619ea.so", at 0x7964154cbe2d, in
#2    Object "/lib/x86_64-linux-gnu/libgallium-26.1.6-1pop0~1787580452~24.04~a5619ea.so", at 0x79641521bef1, in
#1    Object "/lib/x86_64-linux-gnu/libgallium-26.1.6-1pop0~1787580452~24.04~a5619ea.so", at 0x79641522ffc8, in
#0    Object "/lib/x86_64-linux-gnu/libgallium-26.1.6-1pop0~1787580452~24.04~a5619ea.so", at 0x79641630136a, in
Segmentation fault (Address not mapped to object [0x8])

bool XRSwapchain::Create(XrInstance instance, XrSystemId system,
                         XrSession session, float renderScale,
                         std::string &status)
{
    if (ready_)
        return true;
    std::vector<XrViewConfigurationView> views;
    if (!QueryViews(instance, system, session, views, status))
        return false;
    if (views.size() != 2)
    {
        status = "Expected two stereo views, got " + std::to_string(views.size());
        return false;
    }
    std::vector<int64_t> formats;
    if (!QueryFormats(session, formats, status))
        return false;
    constexpr int64_t srgb8Alpha8 = 0x8c43;
    constexpr int64_t rgba8 = 0x8058;
    const auto supported = [&](int64_t format)
    {
        return std::find(formats.begin(), formats.end(), format) != formats.end();
    };
    const int64_t selected =
        supported(srgb8Alpha8) ? srgb8Alpha8 : (supported(rgba8) ? rgba8 : 0);
    if (!selected)
    {
        status = "No compatible RGBA swapchain format";
        return false;
    }
    format_ = selected;

    eyes_.reserve(views.size());
    for (std::size_t eye = 0; eye < views.size(); ++eye)
    {
        const auto &view = views[eye];
        if (!view.recommendedImageRectWidth || !view.recommendedImageRectHeight ||
            !view.recommendedSwapchainSampleCount ||
            view.recommendedImageRectWidth >
                static_cast<uint32_t>(std::numeric_limits<int32_t>::max()) ||
            view.recommendedImageRectHeight >
                static_cast<uint32_t>(std::numeric_limits<int32_t>::max()))
        {
            status = "Invalid recommended swapchain dimensions or sample count";
            Destroy();
            return false;
        }

        eyes_.emplace_back();
        auto &swapchain = eyes_.back();
        const auto scaled = [renderScale](uint32_t recommended, uint32_t maximum)
        {
            uint32_t value =
                static_cast<uint32_t>(recommended * renderScale + 0.5f);
            if (maximum)
                value = std::min(value, maximum);
            return std::max(value, recommended);
        };
        swapchain.width =
            scaled(view.recommendedImageRectWidth, view.maxImageRectWidth);
        swapchain.height =
            scaled(view.recommendedImageRectHeight, view.maxImageRectHeight);

        XrSwapchainCreateInfo info{XR_TYPE_SWAPCHAIN_CREATE_INFO};
        info.usageFlags = XR_SWAPCHAIN_USAGE_COLOR_ATTACHMENT_BIT;
        info.format = selected;
        info.sampleCount = 1;
        info.width = swapchain.width;
        info.height = swapchain.height;
        info.faceCount = 1;
        info.arraySize = 1;
        info.mipCount = 1;
        XrResult result = xrCreateSwapchain(session, &info, &swapchain.handle);
        if (XR_FAILED(result))
        {
            status = "xrCreateSwapchain failed: " +
                std::to_string(static_cast<int>(result));
            Destroy();
            return false;
        }

        uint32_t imageCount = 0;
        result = xrEnumerateSwapchainImages(swapchain.handle, 0, &imageCount,
                                            nullptr);
        if (XR_FAILED(result) || imageCount == 0)
        {
            status = XR_FAILED(result)
                ? "Swapchain image count failed: " +
                    std::to_string(static_cast<int>(result))
                : "Swapchain has no images";
            Destroy();
            return false;
        }
        std::vector<XrSwapchainImageOpenGLKHR> images(
            imageCount, {XR_TYPE_SWAPCHAIN_IMAGE_OPENGL_KHR});
        result = xrEnumerateSwapchainImages(
            swapchain.handle, imageCount, &imageCount,
            reinterpret_cast<XrSwapchainImageBaseHeader *>(images.data()));
        if (XR_FAILED(result))
        {
            status = "Swapchain image enumeration failed: " +
                std::to_string(static_cast<int>(result));
            Destroy();
            return false;
        }
        if (imageCount == 0 || imageCount > images.size())
        {
            status = "Invalid swapchain image count";
            Destroy();
            return false;
        }

        swapchain.textureIds.reserve(imageCount);
        std::cout << "[XRRuntime] Eye " << eye << " | Resolution: "
                  << swapchain.width << "x" << swapchain.height
                  << " | Image count: " << imageCount << " | Format: 0x"
                  << std::hex << selected << std::dec << std::endl;
        for (uint32_t i = 0; i < imageCount; ++i)
        {
            swapchain.textureIds.push_back(images[i].image);
            std::cout << "  Image[" << i << "] GL Texture ID: "
                      << images[i].image << std::endl;
        }
    }
    ready_ = true;
    std::cout << "[XRRuntime] Stereo Swapchains Ready" << std::endl;
    return true;
}
