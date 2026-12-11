"""Functions that interact with the Postcode API."""

import requests as req
import os
import json
from argparse import ArgumentParser

CACHE_FILE = "./postcode_cache.json"

def load_cache() -> dict:
    """Loads the cache from a file and converts it from JSON to a dictionary."""
    # This function is used in Task 3, you can ignore it for now.
    ...


def save_cache(cache: dict):
    """Saves the cache to a file as JSON"""
    # This function is used in Task 3, you can ignore it for now.
    ...

def create_parser() -> ArgumentParser:
    """Creates the command-line argument parser."""
    parser = ArgumentParser(description="Validate/Search for postcode")
    parser.add_argument("--mode","-m",required=True,choices=["validate","complete"] ,help="Enter desired choice")
    parser.add_argument("postcode", type=str, help="Enter postcode")
    return parser

def clean_postcode(postcode: str) -> str:
    """Cleans the postcode in uppercase with no whitepsace"""
    return postcode.strip().upper()


def validate_message(postcode: str) -> str:
    """Returns the message saying whether the postcode is valid."""
    postcode = clean_postcode(postcode)
    if validate_postcode(postcode):
        return f"{postcode} is a valid postcode."
    return f"{postcode} is not a valid postcode."

def complete_message(postcode: str) -> str:
    """Returns up to 5 completions, one per line, or a no-matches message."""
    postcode = clean_postcode(postcode)
    completions = get_postcode_completions(postcode)[:5]
    if not completions:
        return f"No matches for {postcode}."
    return "\n".join(completions)

def validate_postcode(postcode: str) -> bool:
    """Function to confirm postcode exist"""
    if not isinstance(postcode,str):
        raise TypeError("Function expects a string.") 
    clean_postcode = postcode.strip()
    response = req.get(f"https://api.postcodes.io/postcodes/{clean_postcode}/validate")
    if response.status_code != 200:
        raise req.RequestException("Unable to access API.")
    return response.json()["result"]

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
