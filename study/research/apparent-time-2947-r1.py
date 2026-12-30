"""A source-specific obliquity example and a change-of-origin control, not a clock API."""
from math import atan2, cos, degrees, radians, sin

# WYG 790-626. This is the parameter of the historical model.
EPSILON = 23 + 29/60 + 30/3600


def ascension_seconds(lon_deg):
    """Only the obliquity component. Keep the quadrant, including at the solstices."""
    lon = radians(lon_deg)
    ra = atan2(cos(radians(EPSILON))*sin(lon),cos(lon))
    return ((lon_deg-degrees(ra)+180)%360-180)*240


def same_frame(question, term, shift):
    # Linear, unwrapped minutes. Ties deliberately left undecided.
    return (question + shift) - (term + shift)


def branch(minute):
    return '子丑寅卯辰巳午未申酉戌亥'[((minute+60)//120)%12]


if __name__=='__main__':
    for angle in (45,135,225,315):
        s=ascension_seconds(angle)
        print(angle,round(s,6),'sec', round(s/4),'arcmin',4*round(s/4),'sec after rounding')
    for offset in (0,30,12,8,5):
        print(offset, branch(291+offset), same_frame(295,291,offset),295-(291+offset))
