"""Work out the chargeable weight of a parcel."""

VOLUMETRIC_DIVISOR = 5000


def chargeable_kg(scale_kg: float, length_cm: int, width_cm: int, height_cm: int) -> float:
    """Give the larger of the scale weight and the volumetric weight."""
    volumetric_kg = length_cm * width_cm * height_cm / VOLUMETRIC_DIVISOR
    return max(scale_kg, volumetric_kg)
