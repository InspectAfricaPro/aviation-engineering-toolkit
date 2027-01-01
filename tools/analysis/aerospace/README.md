# Aerospace Units

The aerospace utilities provide reference conversions for common engineering
units:

- length: metres, feet, nautical miles, kilometres;
- speed: metres/second, knots, kilometres/hour;
- pressure: pascals, kilopascals, pounds-force per square inch;
- time: seconds, minutes, hours, days; and
- temperature: Kelvin, Celsius, Fahrenheit.

The conversion factors and offsets are standard reference definitions. These
utilities do not replace approved aircraft data or engineering authorization.

## Standard atmosphere

The atmosphere module provides tropospheric International Standard Atmosphere
temperature, pressure, dry-air density, and incompressible dynamic pressure.
It uses SI units and is limited to altitudes from sea level through 11,000 m.

These functions are reference calculations for education and research. They
are not flight-planning guidance or operational atmospheric data.

## Mach number

The airspeed module computes ideal-gas speed of sound and Mach number using
static temperature and true airspeed in SI units. It does not convert calibrated,
equivalent, or indicated airspeed and does not provide operational airspeed
determination.

The CAS/TAS density-ratio helpers use the incompressible relation
`TAS = CAS * sqrt(rho0/rho)`. They do not include compressibility corrections,
instrument errors, position error, or operational airspeed-system behavior.

## Performance

The performance module provides reference wing loading, power-to-weight, lift,
and drag calculations in SI units. It requires explicit coefficients and areas
and does not establish aircraft performance, handling qualities, or operational
flight capability.

## Flight mechanics

The flight-mechanics module provides steady-state, point-mass reference
calculations for level-flight lift, load factor, turn radius, and turn rate.
These simplified equations do not provide operational maneuver guidance or
account for aircraft dynamics, control limitations, or structural limits.

## Propulsion

The propulsion module provides idealized thrust power, propulsive efficiency,
and jet momentum-thrust reference calculations. It uses steady-flow assumptions
and does not establish engine or aircraft performance.
