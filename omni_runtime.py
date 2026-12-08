"""Provider adapters for local and user-supplied AI endpoints.

No account, API key, or hosted service is required for the default Ollama path.
Remote provider credentials are read from environment variables and never persisted.
"""
import base64
import json
import os
import urllib.error
import urllib.parse
import urllib.request


class ProviderError(RuntimeError):
    pass


def _post(url, payload, headers, timeout=180):
    data=json.dumps(payload).encode("utf-8")
    req=urllib.request.Request(url,data=data,headers={"Content-Type":"application/json",**headers})
    try:
        with urllib.request.urlopen(req,timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail=exc.read(4000).decode("utf-8","replace")
        raise ProviderError(f"Provider returned HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise ProviderError(f"Cannot reach configured AI provider: {exc}") from exc


def _image_part(image):
    if not image:
        return None
    raw=open(image,"rb").read()
    mime="image/jpeg" if image.lower().endswith((".jpg",".jpeg")) else "image/png"
    return {"mime":mime,"data":base64.b64encode(raw).decode("ascii")}


def _openai_compatible(prompt, model, base, key, image):
    content=[{"type":"text","text":prompt}]
    if image:
        part=_image_part(image)
        content.append({"type":"image_url","image_url":{"url":f"data:{part['mime']};base64,{part['data']}"}})
    headers={"Authorization":f"Bearer {key}"} if key else {}
    data=_post(base.rstrip("/")+"/chat/completions",{"model":model,"messages":[{"role":"system","content":"You are KAVETH, an evidence-led development agent. Distinguish observations, inferences, and unknowns. Never invent execution or test results."},{"role":"user","content":content}]},headers)
    return data["choices"][0]["message"]["content"]


def _anthropic(prompt, model, key, image):
    content=[{"type":"text","text":prompt}]
    if image:
        part=_image_part(image)
        content.append({"type":"image","source":{"type":"base64","media_type":part["mime"],"data":part["data"]}})
    data=_post("https://api.anthropic.com/v1/messages",{"model":model,"max_tokens":4096,"system":"You are KAVETH, an evidence-led development agent. Distinguish observations, inferences, and unknowns. Never invent execution or test results.","messages":[{"role":"user","content":content}]},{"x-api-key":key,"anthropic-version":"2023-06-01"})
    return "\n".join(x.get("text","") for x in data.get("content",[]) if x.get("type")=="text")


def _gemini(prompt, model, key, image):
    parts=[{"text":prompt}]
    if image:
        part=_image_part(image)
        parts.append({"inline_data":{"mime_type":part["mime"],"data":part["data"]}})
    url=f"https://generativelanguage.googleapis.com/v1beta/models/{urllib.parse.quote(model,safe='')}:generateContent?key={urllib.parse.quote(key)}"
    data=_post(url,{"systemInstruction":{"parts":[{"text":"You are KAVETH, an evidence-led development agent. Distinguish observations, inferences, and unknowns. Never invent execution or test results."}]},"contents":[{"role":"user","parts":parts}],"generationConfig":{"maxOutputTokens":4096}}, {})
    return "\n".join(x.get("text","") for x in data["candidates"][0]["content"]["parts"] if "text" in x)


def complete(prompt, image=None):
    provider=os.getenv("OMNI_PROVIDER","ollama").lower()
    model=os.getenv("OMNI_MODEL")
    if provider in ("ollama","local"):
        base=os.getenv("OMNI_BASE_URL","http://127.0.0.1:11434/v1")
        key=os.getenv("OMNI_API_KEY") or os.getenv("OPENAI_API_KEY")
        return _openai_compatible(prompt,model or "qwen2.5:7b",base,key,image)
    if provider in ("openai","openai-compatible","openrouter","together","groq","deepseek","mistral","xai","custom"):
        key=os.getenv("OMNI_API_KEY") or os.getenv("OPENAI_API_KEY")
        if not key:
            raise ProviderError("Set OMNI_API_KEY (or the provider's documented key variable). For keyless mode use OMNI_PROVIDER=ollama.")
        base=os.getenv("OMNI_BASE_URL","https://api.openai.com/v1")
        if not model:
            raise ProviderError("Set OMNI_MODEL for the selected remote provider.")
        return _openai_compatible(prompt,model,base,key,image)
    if provider=="anthropic":
        key=os.getenv("ANTHROPIC_API_KEY") or os.getenv("OMNI_API_KEY")
        if not key or not model:
            raise ProviderError("Anthropic requires ANTHROPIC_API_KEY and OMNI_MODEL.")
        return _anthropic(prompt,model,key,image)
    if provider in ("google","gemini"):
        key=os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY") or os.getenv("OMNI_API_KEY")
        if not key or not model:
            raise ProviderError("Gemini requires GOOGLE_API_KEY (or GEMINI_API_KEY) and OMNI_MODEL.")
        return _gemini(prompt,model,key,image)
    raise ProviderError(f"Unknown OMNI_PROVIDER: {provider}. Choose ollama, openai-compatible, anthropic, or gemini.")


def available_provider_modes():
    return [
        {"id":"ollama","auth":"none","default":True,"protocol":"OpenAI-compatible local endpoint"},
        {"id":"openai-compatible","auth":"optional for local; required for most remote providers","default":False,"protocol":"Chat Completions"},
        {"id":"anthropic","auth":"API key","default":False,"protocol":"Messages API"},
        {"id":"gemini","auth":"API key","default":False,"protocol":"generateContent"}
    ]
