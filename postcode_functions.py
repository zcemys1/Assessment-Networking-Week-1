"""Functions that interact with the Postcode API."""

import requests as req
import os
import json
from argparse import ArgumentParser

CACHE_FILE = "./postcode_cache.json"

def load_cache() -> dict:
    """Loads the cache from a file and converts it from JSON to a dictionary."""
    if not os.path.exists(CACHE_FILE):
        return {}
    with open(CACHE_FILE,"r") as file:
        return json.load(file)

def save_cache(cache: dict):
    """Saves the cache to a file as JSON"""
    with open(CACHE_FILE, "w") as file:
        json.dump(cache, file)

def validate_postcode(postcode: str) -> bool:
    """Function to confirm postcode exist"""
    if not isinstance(postcode,str):
        raise TypeError("Function expects a string.") 
    clean_postcode = postcode.strip()
    cache = load_cache()
    if clean_postcode in cache:
        return cache[clean_postcode]
    response = req.get(f"https://api.postcodes.io/postcodes/{clean_postcode}/validate")
    if response.status_code != 200:
        raise req.RequestException("Unable to access API.")
    result = response.json()["result"]
    cache[clean_postcode] = result
    save_cache(cache)
    return result

def get_postcode_for_location(lat: float, long: float) -> str:
    """Returns a postcode for given position"""
    if not isinstance(lat,(float)) or not isinstance(long,(float)):
        raise TypeError("Function expects two floats.")
    params = {"lon":long,"lat":lat}
    response = req.get("https://api.postcodes.io/postcodes",params=params)
    if response.status_code == 200:
        result = response.json()["result"]
        if not result:
            return "No relevant postcode found."
        else:
            return result[0]["postcode"]
    if response.status_code == 500:
        raise req.RequestException
    raise ValueError("Unable to access API.")




def get_postcode_completions(postcode_start: str) -> list[str]:
    """Gives a list of postcodes based on when the user enters an incomplete postcode"""
    if not isinstance(postcode_start,str):
        raise TypeError("Function expects a string.")
    clean_postcode = postcode_start.strip()
    response = req.get(f"https://api.postcodes.io/postcodes/{clean_postcode}/autocomplete")
    if response.status_code == 200:
        result = response.json()["result"]
        if not result:
            return []
        else:
            return result
    else:
        raise req.RequestException("Unable to access API.")



def get_postcodes_details(postcodes: list[str]) -> dict:
    """Gets the postcode details for a list of postcodes"""
    if not isinstance(postcodes,list):
        raise TypeError("Function expects a list of strings.")
    postcode_dict = {}
    for postcode in postcodes:
        if not isinstance(postcode,str):
            raise TypeError("Function expects a list of strings.")
        clean_postcode = postcode.strip()
        response = req.get(f"https://api.postcodes.io/postcodes/{clean_postcode}")
        if response.status_code == 200 and response.json()["result"]:
            postcode_dict[postcode] = response.json()["result"]
        elif response.status_code == 500:
            raise req.RequestException("Unable to access API.")
        else:
            postcode_dict[postcode] = "Error has occurred"
    return postcode_dict
