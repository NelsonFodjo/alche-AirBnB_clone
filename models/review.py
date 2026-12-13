#!/usr/bin/python3
"""Defines the Review class."""
from models.base_model import BaseModel


class Review(BaseModel):
    """Represents a Review in the AirBnB clone."""

    place_id = ""
    user_id = ""
    text = ""
