from input_handler import get_address_input
from api_interaction import get_geocode_data
from output_handler import display_coordinates


def main():
    address = get_address_input()
    geocode_data = get_geocode_data(address)
    latitude = geocode_data[0]['lat']
    longitude = geocode_data[0]['lon']
    display_coordinates(latitude, longitude)


if __name__ == "__main__":
    main()
