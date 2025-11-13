"""here is your doc string"""

import pandas as pd

data_read = pd.read_csv("https://pdi.run/f25-2000-photos.csv")

# print (data_read.iloc[1])
# print (data_read.iloc[0])
# print (data_read.iloc[2])
# print (data_read.iloc[3])
# print (data_read.iloc[4])

workouts = {
    'date' : ["04/27/2025", "04/28/2025", "04/29/2025", "04/30/2025", "05/01/2025"],
    'activity' : ["Running", "Swimming", "Rowing", "Exercicse", "Climbing"],
    'duration' : ["1 hour", "1 hour", "1 hour", "1 hour", "1 hour"]
    }

workouts_frame = pd.DataFrame(workouts)


activity = workouts_frame['activity']
val1 = workouts_frame.iloc[2]['activity']

print (activity)
print (val1)
