"""IT3 length relation (Bridge II/III) and JPL astrodynamic parameters."""
from math import pi,sqrt
AU=149597870700.
C=299792458.
GM_EARTH=398600.435507e9
GM_SUN=1.32712440041279419e20
YEAR=365.25*86400
RIN=243*AU
ROUT=RIN*sqrt(3)
RMID=RIN*sqrt(2)
LAMBDA=sqrt(3)*(3+2*sqrt(2))
CLOCK=C*LAMBDA/ROUT
PERIOD=2*pi/CLOCK
NODE_GM=31.6*GM_EARTH
TIME=sqrt(RMID**3/NODE_GM)
OMEGA=CLOCK*TIME
SOLAR=GM_SUN/NODE_GM
if __name__=='__main__':
    for label,num in [('Lc',LAMBDA),('Rout_AU',ROUT/AU),('Rmid_AU',RMID/AU),('clock_rad_s',CLOCK),
                      ('hours',PERIOD/3600),('light_radius_AU',C/CLOCK/AU),
                      ('time_unit_yr',TIME/YEAR),('omega',OMEGA),('s',SOLAR),
                      ('rms_primary_in_c',2*LAMBDA/3),('rms_secondary_in_c',LAMBDA/sqrt(3)),
                      ('minimum_primary_force_RMS_in_m_s2',sqrt(2)*RMID*CLOCK**2/3)]:
        print(label,num)
