# Configuration file for DC Power Studies Cost Estimator
# Advanced settings and constants

# Default Configuration Values
DEFAULT_CONFIG = {
    # Project defaults
    "default_project_name": "Project-Alpha",
    "default_it_capacity": 10.0,
    "default_mechanical_load": 7.0,
    "default_house_load": 3.0,
    "default_tier_level": "Tier IV",
    "default_delivery_type": "Standard",
    "default_report_complexity": "Standard",
    "default_client_meetings": 3,
    "default_customer_type": "New Customer",
    "default_custom_margin": 15,
    "default_bus_calibration": 1.3,
    
    # Rate defaults (INR per hour)
    "default_senior_rate": 2200,
    "default_mid_rate": 1200,
    "default_junior_rate": 800,
    
    # Study complexity factors defaults
    "default_load_flow_factor": 1.0,
    "default_short_circuit_factor": 1.0,
    "default_pdc_factor": 1.0,
    "default_arc_flash_factor": 1.0,
    
    # Resource allocation defaults (%)
    "default_senior_allocation": 20,
    "default_mid_allocation": 30,
    "default_junior_allocation": 50,
    
    # Other factors
    "default_urgency_multiplier": 1.3,
    "default_meeting_cost": 8000,
    "default_repeat_discount": 10,
    
    # Report costs defaults (INR)
    "default_load_flow_report_cost": 8000,
    "default_short_circuit_report_cost": 10000,
    "default_pdc_report_cost": 15000,
    "default_arc_flash_report_cost": 12000,
    
    # Additional services defaults
    "default_site_visits": 2,
    "default_site_visit_cost": 12000,
    "default_num_labels": 50,
    "default_cost_per_label": 150,
    "default_stickering_cost": 25000,
    "default_training_sessions": 1,
    "default_training_cost_per_session": 15000,
}

# Engineering Constants
ENGINEERING_CONSTANTS = {
    # Tier bus factors (buses per MW)
    "tier_bus_factors": {
        "Tier I": 1.5,
        "Tier II": 1.7,
        "Tier III": 2.0,
        "Tier IV": 2.3
    },
    
    # Tier complexity factors
    "tier_complexity_factors": {
        "Tier I": 1.0,
        "Tier II": 1.2,
        "Tier III": 1.5,
        "Tier IV": 2.0
    },
    
    # Base hours per bus for each study type
    "base_hours_per_bus": {
        "load_flow": 0.8,
        "short_circuit": 1.0,
        "pdc": 1.5,
        "arc_flash": 1.2
    },
    
    # Report complexity multipliers
    "report_complexity_multipliers": {
        "Basic": 0.8,
        "Standard": 1.0,
        "Premium": 1.5
    }
}

# Input Validation Ranges
VALIDATION_RANGES = {
    # Capacity ranges (MW)
    "it_capacity_range": (0.0, 200.0),
    "mechanical_load_range": (0.0, 100.0),
    "house_load_range": (0.0, 50.0),
    
    # Rate ranges (INR per hour)
    "senior_rate_range": (1000, 8000),
    "mid_rate_range": (500, 5000),
    "junior_rate_range": (300, 2000),
    
    # Factor ranges
    "complexity_factor_range": (0.3, 3.0),
    "calibration_factor_range": (0.5, 2.5),
    "urgency_multiplier_range": (1.0, 3.0),
    "margin_range": (0, 50),
    "discount_range": (0, 25),
    
    # Allocation ranges (%)
    "allocation_range": (10, 70),
    
    # Meeting and service ranges
    "client_meetings_range": (0, 20),
    "site_visits_range": (0, 20),
    "training_sessions_range": (0, 10),
    "num_labels_range": (0, 500),
    
    # Cost ranges (INR)
    "meeting_cost_range": (2000, 25000),
    "site_visit_cost_range": (0, 50000),
    "label_cost_range": (0, 500),
    "stickering_cost_range": (0, 100000),
    "training_cost_range": (0, 50000),
    "report_cost_range": (0, 50000)
}

# UI Configuration
UI_CONFIG = {
    # Color scheme
    "primary_gradient": "linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #f5576c 75%, #4facfe 100%)",
    "header_gradient": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
    "credit_gradient": "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
    "section_gradient": "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
    "card_background": "linear-gradient(135deg, rgba(255,255,255,0.9) 0%, rgba(255,255,255,0.7) 100%)",
    "results_gradient": "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
    
    # Typography
    "primary_font": "'Inter', sans-serif",
    "header_font_size": "2.8rem",
    "section_font_size": "1.4rem",
    "body_font_size": "0.9rem",
    
    # Spacing
    "card_padding": "1.5rem",
    "section_margin": "2rem 0 1.5rem 0",
    "card_border_radius": "15px",
    "header_border_radius": "20px"
}

# Professional Settings
PROFESSIONAL_CONFIG = {
    # Developer information
    "developer_name": "Abhishek Diwanji",
    "department": "Power Systems Engineering Department",
    "version": "3.0 Enhanced Professional Edition",
    "classification": "Professional Engineering Tool",
    
    # Application metadata
    "app_title": "Data Center Power System Studies",
    "app_subtitle": "Professional Cost Estimation Platform",
    "app_description": "Advanced Engineering Solution for Comprehensive Power Studies Analysis",
    
    # Security settings
    "hide_streamlit_menu": True,
    "hide_footer": True,
    "hide_header": True,
    
    # Performance settings
    "enable_caching": True,
    "session_timeout": 3600,  # 1 hour in seconds
}

# Calculation Constants
CALCULATION_CONSTANTS = {
    # Minimum values to prevent division by zero
    "minimum_buses": 1,
    "minimum_hours": 0.1,
    "minimum_cost": 0,
    
    # Precision settings
    "cost_precision": 0,  # Round to nearest rupee
    "hours_precision": 1,  # Round to 1 decimal place
    "percentage_precision": 0,  # Round to nearest percent
    
    # Mathematical constants
    "normalization_threshold": 0.01,  # For resource allocation normalization
}

# Export these configurations for use in main application
__all__ = [
    'DEFAULT_CONFIG',
    'ENGINEERING_CONSTANTS', 
    'VALIDATION_RANGES',
    'UI_CONFIG',
    'PROFESSIONAL_CONFIG',
    'CALCULATION_CONSTANTS'
]