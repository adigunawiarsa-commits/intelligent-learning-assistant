"""Ekstensi tepercaya yang didaftarkan eksplisit oleh pengembang."""
from typing import Callable

class PluginRegistry:
    def __init__(self):
        self._plugins = {}
    def register(self, name: str, handler: Callable):
        if name in self._plugins or not callable(handler):
            raise ValueError("Plugin duplikat atau tidak valid")
        self._plugins[name] = handler
    def run(self, name, **kwargs):
        return self._plugins[name](**kwargs)
