"""OpenDesign Cloud subscription models. Hermes handles credentials and model listing."""
from providers import register_provider
from providers.base import ProviderProfile


class OpenDesignProfile(ProviderProfile):
    def build_api_kwargs_extras(self, *, reasoning_config=None, model=None, **context):
        if isinstance(reasoning_config, dict) and reasoning_config.get("enabled") is not False:
            effort = reasoning_config.get("effort")
            if effort in ("minimal", "low", "medium", "high", "xhigh"):
                return {}, {"reasoning_effort": effort}
        return {}, {}


register_provider(OpenDesignProfile(
    name="opendesign",
    display_name="OpenDesign",
    aliases=("open-design",),
    auth_type="api_key",
    env_vars=("OPENDESIGN_API_KEY", "OPENDESIGN_ROUTER_API_KEY"),
    base_url="https://amr-link.open-design.ai/v1",
    hostnames=("amr-link.open-design.ai",),
    signup_url="https://open-design.ai/cloud/dashboard",
    description="Use OpenDesign Cloud models with your workspace API key",
    fallback_models=("deepseek-v4.1-flash", "deepseek-v4-pro", "kimi-k3.2-flash", "glm-5.3-flash", "glm-5.4"),
))
