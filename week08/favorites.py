
import json


class FavoritesManager:
    def __init__(self, filename):
        self.filename = filename
        self.favorites = self._load()

    def _load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
                if isinstance(data, dict):
                    return data
                return {}
        except (OSError, ValueError):
            return {}

    def _save(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.favorites, file, indent=4)

    def add(self, name, location):
        name = name.lower()
        if name in self.favorites:
            return False

        self.favorites[name] = location
        self._save()
        return True

    def remove(self, name):
        name = name.lower()
        if name not in self.favorites:
            return False

        del self.favorites[name]
        self._save()
        return True

    def list_all(self):
        return self.favorites.copy()

    def get_location(self, name):
        return self.favorites.get(name.lower())
