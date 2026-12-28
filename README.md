# Rural-clinic-
DIESEL VS SOLAR USE FOR A RURAL CLINIC IN ISIOLO
=================================================
Name:       Paul Mwini Muia
Reg. No.:   FEE3/6935/2026
A rural clinic in Isiolo needs electricity every day for lighting, vaccine refrigeration and basic equipment. 

WHAT THIS PROGRAM DOES
----------------------
This program compares two options for the rural clinic over 10 years: (a) keep the diesel generator (cheap to start, but fuel and servicing are paid every year) and (b) install solar (a large up-front cost, then very small running costs).
It also checks what happens if the diesel price goes down or up by 20%.

FILES IN THIS FOLDER
--------------------
rural clinic.py        The Python program (run this one).
parameters.txt   The input data (load, prices, costs). You can edit it.
results.txt      Created by the program: yearly cost table and payback times.
plot.png         Created by the program: graph of cumulative cost over 10 years.

WHAT YOU NEED
-------------
- Python 3 (for example, installed with Thonny)
- Matplotlib (the graph library). If it is missing, install it with:
      pip install matplotlib

HOW TO RUN
----------
1. Put clinic.py and parameters.txt in the same folder.
2. Open clinic.py in Thonny.
3. Click Run.
4. Read the results in the console, or open results.txt.
5. Close the graph window when you are done.

THE INPUT FILE (parameters.txt)
-------------------------------
One value per line, written as  name = value
All values must be greater than 0.

  daily_load        = 15        (kWh per day)
  diesel_price      = 232.17    (Ksh per litre)
  fuel_use          = 0.35      (litres per kWh)
  gen_maintenance   = 104000    (Ksh per year)
  solar_capital     = 1000000   (Ksh, one-off cost)
  solar_maintenance = 10000     (Ksh per year)
  years             = 10        (time period)

If a value is zero, negative or the file is missing, the program stops
and shows an input error. It never changes your parameters.txt file.

WHAT THE PROGRAM CALCULATES
---------------------------
Generator cost per year = (daily load x fuel use x 365 x diesel price)
                          + generator maintenance
Solar cumulative cost   = solar capital + (solar maintenance x years)
Payback (years)         = solar capital / (generator cost per year
                          - solar maintenance)

EXPECTED RESULTS (with the data given)
--------------------------------------
Generator cost per year : Ksh 548,896
Payback time            : 1.86 years
Diesel price -20%       : 2.22 years
Diesel price +20%       : 1.59 years
After 10 years          : generator Ksh 5,488,958 vs solar Ksh 1,100,000

TESTS
-----
The program runs 6 tests every time and prints "All 6 tests passed".
Two are checked by hand (generator cost and payback), two check year 1 and
year 10 of the solar cost, one checks that higher diesel prices pay back
sooner, and one checks that a negative price is rejected.

ASSUMPTIONS AND LIMITS
----------------------
- The rural clinic operates 365 days a year.
- Load and  local diesel prices in Isiolo stay the same every year over the 10 year period.
- The solar system lasts longer than 10 years.
- The maintenance costs for both generator and solar remain the same every year over the 10 year period.


DATA SOURCES
------------
Daily load: WHO | Diesel price: EPRA | Fuel use and generator
maintenance: NREL | Solar cost, lifespan and maintenance: IRENA
