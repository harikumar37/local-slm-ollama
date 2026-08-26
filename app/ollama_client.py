import requests


class OllamaClient:
    def __init__(self, base_url="http://localhost:11434"):
        self.base_url = base_url.rstrip("/")

    def is_available(self):
        """Check whether Ollama is running locally."""
        try:
            response = requests.get(
                self.base_url,
                timeout=5
            )
            return response.status_code == 200

        except requests.RequestException:
            return False

    def get_models(self):
        """Get all locally installed Ollama models."""
        response = requests.get(
            f"{self.base_url}/api/tags",
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return [
            model["name"]
            for model in data.get("models", [])
        ]

    def generate(
        self,
        model,
        prompt,
        temperature=0.2,
        max_tokens=256,
        context_size=4096
    ):
        """Generate text using a local Ollama model."""

        payload = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens,
                "num_ctx": context_size
            }
        }

        response = requests.post(
            f"{self.base_url}/api/chat",
            json=payload,
            timeout=900
        )

        response.raise_for_status()

        return response.json()