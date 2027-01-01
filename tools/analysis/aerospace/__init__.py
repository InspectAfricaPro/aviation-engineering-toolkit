"""Reference aerospace engineering utilities.

Current utilities provide unit conversions for common engineering quantities.
They do not replace approved aircraft data or engineering authorization.
"""

from .airspeed import (
    calibrated_airspeed_from_tas,
    mach_number,
    speed_of_sound_m_per_s,
    true_airspeed_from_cas,
)
from .atmosphere import (
    dynamic_pressure_pa,
    isa_density_kg_per_m3,
    isa_pressure_pa,
    isa_temperature_k,
)
from .flight_mechanics import (
    level_flight_lift_required,
    load_factor_from_bank_angle,
    turn_radius_m,
    turn_rate_rad_per_s,
)
from .performance import (
    drag_force_n,
    lift_force_n,
    power_to_weight,
    wing_loading,
)
from .propulsion import (
    ideal_jet_thrust_n,
    propulsive_efficiency,
    thrust_power_w,
)
from .units import (
    convert_length,
    convert_pressure,
    convert_speed,
    convert_temperature,
    convert_time,
)

__all__ = [
    "level_flight_lift_required",
    "load_factor_from_bank_angle",
    "calibrated_airspeed_from_tas",
    "dynamic_pressure_pa",
    "isa_density_kg_per_m3",
    "isa_pressure_pa",
    "isa_temperature_k",
    "drag_force_n",
    "lift_force_n",
    "ideal_jet_thrust_n",
    "mach_number",
    "speed_of_sound_m_per_s",
    "turn_rate_rad_per_s",
    "turn_radius_m",
    "power_to_weight",
    "propulsive_efficiency",
    "true_airspeed_from_cas",
    "thrust_power_w",
    "wing_loading",
    "convert_length",
    "convert_pressure",
    "convert_speed",
    "convert_temperature",
    "convert_time",
]
