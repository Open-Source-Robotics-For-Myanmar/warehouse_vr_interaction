#include "platform/linux/LinuxGraphicsContext.hh"

#include <EGL/egl.h>
#include <GL/gl.h>
#include <GL/glx.h>
#include <X11/Xlib.h>

#define XR_USE_GRAPHICS_API_OPENGL
#define XR_USE_PLATFORM_EGL
#define XR_USE_PLATFORM_XLIB
#include <openxr/openxr_platform.h>

#include <cstdlib>
#include <iostream>
#include <sstream>

namespace vr::platform
{
namespace
{
PFN_xrVoidFunction EglGetProcAddress(const char *name)
{
    return reinterpret_cast<PFN_xrVoidFunction>(eglGetProcAddress(name));
}

bool WaylandQt()
{
    const char *qtPlatform = std::getenv("QT_QPA_PLATFORM");
    if (qtPlatform && std::string(qtPlatform).find("wayland") != std::string::npos)
        return true;
    if (qtPlatform && (std::string(qtPlatform) == "xcb" ||
                       std::string(qtPlatform) == "offscreen"))
        return false;
    const char *session = std::getenv("XDG_SESSION_TYPE");
    return session && std::string(session) == "wayland";
}
}

struct LinuxGraphicsContext::Binding
{
    XrGraphicsBindingOpenGLXlibKHR glx{
        XR_TYPE_GRAPHICS_BINDING_OPENGL_XLIB_KHR};
    XrGraphicsBindingEGLMNDX egl{XR_TYPE_GRAPHICS_BINDING_EGL_MNDX};
    bool isEgl = false;
};

LinuxGraphicsContext::LinuxGraphicsContext() = default;
LinuxGraphicsContext::~LinuxGraphicsContext() = default;

bool LinuxGraphicsContext::HasCurrentContext() const
{
    return eglGetCurrentContext() != EGL_NO_CONTEXT ||
           (glXGetCurrentDisplay() && glXGetCurrentContext() &&
            glXGetCurrentDrawable());
}

std::string LinuxGraphicsContext::Describe() const
{
    const auto text = [](GLenum name)
    {
        const auto *value = glGetString(name);
        return value ? reinterpret_cast<const char *>(value) : "?";
    };
    std::ostringstream out;
    out << "OpenGL Vendor: " << text(GL_VENDOR)
        << "\nOpenGL Renderer: " << text(GL_RENDERER)
        << "\nOpenGL Version: " << text(GL_VERSION);
    return out.str();
}

std::string LinuxGraphicsContext::OpenXRGraphicsExtension() const
{
    return WaylandQt() ? XR_MNDX_EGL_ENABLE_EXTENSION_NAME
                       : XR_KHR_OPENGL_ENABLE_EXTENSION_NAME;
}

bool LinuxGraphicsContext::CaptureCurrent(std::string &error)
{
    Release();
    binding_ = std::make_unique<Binding>();

    const EGLContext eglContext = eglGetCurrentContext();
    if (eglContext != EGL_NO_CONTEXT)
    {
        const EGLDisplay display = eglGetCurrentDisplay();
        EGLint configId = 0;
        if (display == EGL_NO_DISPLAY ||
            eglQueryContext(display, eglContext, EGL_CONFIG_ID, &configId) != EGL_TRUE)
        {
            error = "Current EGL context has no queryable display/config";
            Release();
            return false;
        }
        EGLConfig config = nullptr;
        EGLint count = 0;
        const EGLint attributes[] = {EGL_CONFIG_ID, configId, EGL_NONE};
        if (eglChooseConfig(display, attributes, &config, 1, &count) != EGL_TRUE ||
            count != 1)
        {
            error = "Current EGL config could not be recovered";
            Release();
            return false;
        }

        binding_->egl.getProcAddress = EglGetProcAddress;
        binding_->egl.display = display;
        binding_->egl.config = config;
        binding_->egl.context = eglContext;
        binding_->isEgl = true;
        context_ = reinterpret_cast<void *>(eglContext);
        eglContext_ = true;
        std::cout << "[XRRuntime] EGL Context Ready\n" << Describe() << std::endl;
        return true;
    }

    Display *display = glXGetCurrentDisplay();
    GLXContext context = glXGetCurrentContext();
    const GLXDrawable drawable = glXGetCurrentDrawable();
    if (!display || !context || !drawable)
    {
        error = "No current EGL or GLX context in render event";
        Release();
        return false;
    }
    std::cout << "[XRRuntime] GLX Context Ready\n" << Describe() << std::endl;

    int configId = 0;
    int screen = 0;
    if (glXQueryContext(display, context, GLX_FBCONFIG_ID, &configId) != 0 ||
        glXQueryContext(display, context, GLX_SCREEN, &screen) != 0)
    {
        error = "GLX context query failed";
        Release();
        return false;
    }

    const int attributes[] = {GLX_FBCONFIG_ID, configId, None};
    int configCount = 0;
    GLXFBConfig *configs =
        glXChooseFBConfig(display, screen, attributes, &configCount);
    if (!configs || configCount == 0)
    {
        if (configs)
            XFree(configs);
        error = "GLX FBConfig not found";
        Release();
        return false;
    }
    const GLXFBConfig config = configs[0];
    XFree(configs);

    int visualId = 0;
    if (glXGetFBConfigAttrib(display, config, GLX_VISUAL_ID, &visualId) != 0 ||
        visualId == 0)
    {
        error = "GLX Visual ID unavailable";
        Release();
        return false;
    }

    binding_->glx.xDisplay = display;
    binding_->glx.visualid = static_cast<uint32_t>(visualId);
    binding_->glx.glxFBConfig = config;
    binding_->glx.glxDrawable = drawable;
    binding_->glx.glxContext = context;
    context_ = context;
    eglContext_ = false;
    return true;
}

void LinuxGraphicsContext::Release()
{
    binding_.reset();
    context_ = nullptr;
    eglContext_ = false;
}

bool LinuxGraphicsContext::IsCapturedContextCurrent() const
{
    if (!context_)
        return false;
    return eglContext_
        ? reinterpret_cast<void *>(eglGetCurrentContext()) == context_
        : glXGetCurrentContext() == context_;
}

const void *LinuxGraphicsContext::OpenXRGraphicsBinding() const
{
    if (!binding_)
        return nullptr;
    return binding_->isEgl ? static_cast<const void *>(&binding_->egl)
                           : static_cast<const void *>(&binding_->glx);
}

void LinuxGraphicsContext::DisableVsync()
{
    if (eglContext_)
    {
        const EGLDisplay display = eglGetCurrentDisplay();
        if (display != EGL_NO_DISPLAY)
            eglSwapInterval(display, 0);
        return;
    }

    Display *display = glXGetCurrentDisplay();
    const GLXDrawable drawable = window_
        ? static_cast<GLXDrawable>(window_)
        : glXGetCurrentDrawable();
    if (!display || !drawable)
        return;
    using SwapIntervalFn = void (*)(Display *, GLXDrawable, int);
    const auto swapInterval = reinterpret_cast<SwapIntervalFn>(
        glXGetProcAddressARB(
            reinterpret_cast<const GLubyte *>("glXSwapIntervalEXT")));
    if (!swapInterval)
        return;
    swapInterval(display, drawable, 0);
    if (!vsyncReported_)
    {
        vsyncReported_ = true;
        std::cout << "[XRRuntime] GUI window vsync disabled so the VR loop "
                     "can run at the headset refresh rate"
                  << std::endl;
    }
}
}
