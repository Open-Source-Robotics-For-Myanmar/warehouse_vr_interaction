#pragma once

#include <set>
#include <string>
#include <vector>

#include <openxr/openxr.h>

namespace vr::xr
{
// XrInstance + XrSystemId and checks for the selected OpenGL binding.
class XRInstance
{
public:
    ~XRInstance() { Destroy(); }

    // The selected graphics binding extension is required; `optional`
    // extensions are enabled when available.
    bool Create(const std::vector<std::string> &optional,
                const std::string &graphicsExtension, std::string &status);
    // Instance/system properties, blend modes, and binding requirements. Fills
    // `status` with the summary shown in the GUI.
    bool QuerySystem(const std::string &graphicsExtension, std::string &status);
    void Destroy();

    XrInstance Handle() const { return instance_; }
    XrSystemId System() const { return system_; }
    bool Enabled(const std::string &extension) const
    {
        return enabled_.count(extension) > 0;
    }
    const std::set<std::string> &EnabledExtensions() const { return enabled_; }
    const std::string &RuntimeName() const { return runtimeName_; }
    const std::string &SystemName() const { return systemName_; }

private:
    XrInstance instance_ = XR_NULL_HANDLE;
    XrSystemId system_ = XR_NULL_SYSTEM_ID;
    std::set<std::string> enabled_;
    std::string runtimeName_;
    std::string systemName_;
};

// "<what> failed: <XrResult>"
std::string Failure(const std::string &what, XrResult result);
}
