from geopy.geocoders import Nominatim

def get_location_name(latitude, longitude):
    geolocation =Nominatim(user_agent="my_app")
    location = geolocation.reverse(f"{latitude},{longitude}")
    return location.address

print(get_location_name(40.743492,72.355765))