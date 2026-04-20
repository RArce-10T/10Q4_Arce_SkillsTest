# Numerical Python and MATLAB Plotting Library
from pyscript import display, document
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt
# Preload to avoid font cache message during user action
plt.figure()
plt.plot([0,0], [0,0], [0,0], [0,0], [0,0])
plt.close()


def ozonegraph(e):
    document.getElementById('output').innerHTML = ' '

    numberabsences = np.array([0, 2, 4, 6, 8])
    days= np.array(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])

    number_of_absences = plt.plot(days, numberabsences, marker='o')
    plt.show(number_of_absences) # Displaying
    plt.title("Weekly Absences (Absences)") # Title
    plt.xlabel('Days')
    plt.ylabel('Number Absences')