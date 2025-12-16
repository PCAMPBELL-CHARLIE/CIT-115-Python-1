# name input
s_name = input('What is your name:')
# earth weight input
earth_weight = float(input('What is your weight:'))
# final statement
print ( s_name ,"here are your weights on our Solar System's planets:")

# planets gravity

mercury_gravity = 0.38
venus_gravity = 0.91
moon_gravity = 0.165
mars_gravity = 0.38
jupiter_gravity = 2.34
saturn_gravity = 0.93
uranus_gravity = 0.92
neptune_gravity = 1.12
pluto_gravity = 0.066

# equations for each planet

gMercury = float(earth_weight * mercury_gravity)
gVenus = float(earth_weight * venus_gravity)
gMoon = float(earth_weight * moon_gravity)
gMars = float(earth_weight * mars_gravity)
gJupiter = float(earth_weight * jupiter_gravity)
gSaturn = float(earth_weight * saturn_gravity)
gUranus = float(earth_weight * uranus_gravity)
gNeptune = float(earth_weight * neptune_gravity)
gPluto = float(earth_weight * pluto_gravity)

# outputs for weight conversions on each planet

print (f'Weight on Mercury:    {gMercury:>10,.2f}')
print (f'Weight on Venus:      {gVenus:>10,.2f}')
print (f'Weight on our Moon:   {gMoon:>10,.2f}')
print (f'Weight on Mars:       {gMars:>10,.2f}')
print (f'Weight on Jupiter:    {gJupiter:>10,.2f}')
print (f'Weight on Saturn:     {gSaturn:>10,.2f}')
print (f'Weight on Uranus:     {gUranus:>10,.2f}')
print (f'Weight on Neptune:    {gNeptune:>10,.2f}')
print (f'Weight on Pluto:      {gPluto:>10,.2f}')
