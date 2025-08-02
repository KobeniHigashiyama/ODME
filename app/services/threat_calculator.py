from typing import List, Dict
from app.schemas.schemas import AnomalyAttributeCreate


class ThreatCalculator:
    """
    Threat level calculator for mythological anomalies.
    
    Calculation logic:
    1. Base threat depends on anomaly category
    2. Attributes can increase or decrease threat
    3. Some attribute combinations provide bonuses
    """
    
    # Base threat levels by category
    BASE_THREAT_LEVELS = {
        "Ghost": 40,
        "Elemental": 60,
        "Shapeshifter": 70,
        "WaterSpirit": 45,
        "Demon": 80,
        "Rusalka": 50,
        "NoonWitch": 75,
        "Bogeyman": 25,
    }
    
    # Attribute multipliers
    ATTRIBUTE_MULTIPLIERS = {
        "aggressiveness": {
            "low": 0.8,
            "medium": 1.0,
            "high": 1.5,
            "extreme": 2.0,
        },
        "size": {
            "small": 0.7,
            "medium": 1.0,
            "large": 1.3,
            "huge": 1.8,
        },
        "intelligence": {
            "primitive": 0.6,
            "average": 1.0,
            "high": 1.4,
            "genius": 1.7,
        }
    }
    
    # Special attribute bonuses
    SPECIAL_BONUSES = {
        "origin": {
            "Slavic": 10,
            "Germanic": 8,
            "Celtic": 12,
            "Ancient": 15,
        },
        "entity": {
            "WaterSpirit": 5,
            "Demon": 20,
            "NoonWitch": 15,
            "Rusalka": 8,
        }
    }
    
    @classmethod
    def calculate_threat_level(cls, category: str, attributes: List[AnomalyAttributeCreate]) -> int:
        """
        Calculates threat level based on category and attributes.
        
        Args:
            category: Anomaly category
            attributes: List of anomaly attributes
            
        Returns:
            Threat level from 0 to 100
        """
        # Start with base threat level
        threat_level = cls.BASE_THREAT_LEVELS.get(category, 40)
        
        # Convert attributes to dictionary for convenience
        attributes_dict = {attr.key: attr.value for attr in attributes}
        
        # Apply multipliers
        for attr_key, attr_value in attributes_dict.items():
            if attr_key in cls.ATTRIBUTE_MULTIPLIERS:
                multiplier = cls.ATTRIBUTE_MULTIPLIERS[attr_key].get(attr_value, 1.0)
                threat_level = int(threat_level * multiplier)
        
        # Add bonuses
        for attr_key, attr_value in attributes_dict.items():
            if attr_key in cls.SPECIAL_BONUSES:
                bonus = cls.SPECIAL_BONUSES[attr_key].get(attr_value, 0)
                threat_level += bonus
        
        # Limit threat level from 0 to 100
        threat_level = max(0, min(100, threat_level))
        
        return threat_level 