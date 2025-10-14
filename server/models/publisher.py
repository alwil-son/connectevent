"""
Publisher model for the crowdfunding platform.

This module defines the Publisher model representing game publishers on the platform.
"""
from . import db
from .base import BaseModel
from sqlalchemy.orm import validates, relationship

class Publisher(BaseModel):
    """
    Represents a game publisher on the crowdfunding platform.
    
    A publisher can have multiple games and has a name and description.
    """
    __tablename__ = 'publishers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text)
    
    # One-to-many relationship: one publisher has many games
    games = relationship("Game", back_populates="publisher")

    @validates('name')
    def validate_name(self, key: str, name: str) -> str:
        """
        Validate the publisher name.
        
        Args:
            key: The name of the attribute being validated
            name: The name value to validate
            
        Returns:
            The validated name
            
        Raises:
            ValueError: If the name is invalid
        """
        return self.validate_string_length('Publisher name', name, min_length=2)

    @validates('description')
    def validate_description(self, key: str, description: str | None) -> str | None:
        """
        Validate the publisher description.
        
        Args:
            key: The name of the attribute being validated
            description: The description value to validate
            
        Returns:
            The validated description or None
            
        Raises:
            ValueError: If the description is invalid
        """
        return self.validate_string_length('Description', description, min_length=10, allow_none=True)

    def __repr__(self) -> str:
        """
        Return a string representation of the publisher.
        
        Returns:
            A string describing the publisher with its name
        """
        return f'<Publisher {self.name}>'

    def to_dict(self) -> dict:
        """
        Convert the publisher object to a dictionary.
        
        Returns:
            A dictionary representation of the publisher including game count
        """
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'game_count': len(self.games) if self.games else 0
        }