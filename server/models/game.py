"""
Game model for the crowdfunding platform.

This module defines the Game model representing games that can be funded on the platform.
"""
from . import db
from .base import BaseModel
from sqlalchemy.orm import validates, relationship

class Game(BaseModel):
    """
    Represents a game available for crowdfunding.
    
    A game has a title, description, star rating, and belongs to both a category and publisher.
    """
    __tablename__ = 'games'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    star_rating = db.Column(db.Float, nullable=True)
    
    # Foreign keys for one-to-many relationships
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)
    publisher_id = db.Column(db.Integer, db.ForeignKey('publishers.id'), nullable=False)
    
    # One-to-many relationships (many games belong to one category/publisher)
    category = relationship("Category", back_populates="games")
    publisher = relationship("Publisher", back_populates="games")
    
    @validates('title')
    def validate_name(self, key: str, name: str) -> str:
        """
        Validate the game title.
        
        Args:
            key: The name of the attribute being validated
            name: The title value to validate
            
        Returns:
            The validated title
            
        Raises:
            ValueError: If the title is invalid
        """
        return self.validate_string_length('Game title', name, min_length=2)
    
    @validates('description')
    def validate_description(self, key: str, description: str | None) -> str | None:
        """
        Validate the game description.
        
        Args:
            key: The name of the attribute being validated
            description: The description value to validate
            
        Returns:
            The validated description or None
            
        Raises:
            ValueError: If the description is invalid
        """
        if description is not None:
            return self.validate_string_length('Description', description, min_length=10, allow_none=True)
        return description
    
    def __repr__(self) -> str:
        """
        Return a string representation of the game.
        
        Returns:
            A string describing the game with its title and ID
        """
        return f'<Game {self.title}, ID: {self.id}>'

    def to_dict(self) -> dict:
        """
        Convert the game object to a dictionary.
        
        Returns:
            A dictionary representation of the game with nested publisher and category objects
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'publisher': {'id': self.publisher.id, 'name': self.publisher.name} if self.publisher else None,
            'category': {'id': self.category.id, 'name': self.category.name} if self.category else None,
            'starRating': self.star_rating  # Changed from star_rating to starRating
        }