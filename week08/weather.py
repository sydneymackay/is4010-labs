
import argparse
import os
import sys

if __package__:
    from .favorites import FavoritesManager
    from .weather_api import WeatherAPI, format_current_weather, format_forecast
else:
    from favorites import FavoritesManager
    from weather_api import WeatherAPI, format_current_weather, format_forecast


FAVORITES_FILE = "favorites.json"


def load_api_key():
    key = os.environ.get("WEATHER_API_KEY")
    if key:
        return key

    try:
        if __package__:
            from . import config
        else:
            import config

        return (
            getattr(config, "WEATHER_API_KEY", None)
            or getattr(config, "API_KEY", None)
        )
    except ImportError:
        return None


def build_parser():
    parser = argparse.ArgumentParser(description="Weather application")
    subparsers = parser.add_subparsers(dest="command", required=True)

    current = subparsers.add_parser("current")
    current.add_argument("location")

    forecast = subparsers.add_parser("forecast")
    forecast.add_argument("location")
    forecast.add_argument("--days", type=int, default=3)

    favorites = subparsers.add_parser("favorites")
    actions = favorites.add_subparsers(dest="favorites_command", required=True)

    add = actions.add_parser("add")
    add.add_argument("name")
    add.add_argument("location")

    actions.add_parser("list")

    remove = actions.add_parser("remove")
    remove.add_argument("name")

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    manager = FavoritesManager(FAVORITES_FILE)

    if args.command == "favorites":
        if args.favorites_command == "add":
            if not manager.add(args.name, args.location):
                print("Favorite already exists.", file=sys.stderr)
                return 1

            print("Favorite added.")
            return 0

        if args.favorites_command == "remove":
            if not manager.remove(args.name):
                print("Favorite not found.", file=sys.stderr)
                return 1

            print("Favorite removed.")
            return 0

        if args.favorites_command == "list":
            favorites = manager.list_all()

            if not favorites:
                print("No favorites saved.")

            for name, location in favorites.items():
                print(f"{name}: {location}")

            return 0

    api_key = load_api_key()

    if not api_key:
        print("Missing API key.", file=sys.stderr)
        return 1

    api = WeatherAPI(api_key)
    location = manager.get_location(args.location) or args.location

    try:
        if args.command == "current":
            data = api.get_current_weather(location)

            if data is None:
                print("Weather request failed.", file=sys.stderr)
                return 1

            print(format_current_weather(data))

        elif args.command == "forecast":
            data = api.get_forecast(location, args.days)

            if data is None:
                print("Forecast request failed.", file=sys.stderr)
                return 1

            print(format_forecast(data))

    except ValueError as error:
        print(error, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
