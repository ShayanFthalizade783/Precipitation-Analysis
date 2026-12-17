import numpy
import matplotlib.pyplot as plt

with open("precipitation_fall_2019.txt","r") as precipitationFile2019:
    precipitationData2019=precipitationFile2019.readlines()

with open("precipitation_fall_2020.txt","r") as precipitationFile2020:
    precipitationData2020=precipitationFile2020.readlines()

with open("precipitation_fall_2021.txt","r") as precipitationFile2021:
    precipitationData2021=precipitationFile2021.readlines()


precipitationArray2019=numpy.array(precipitationData2019)
precipitationArray2019=precipitationArray2019.astype(float)
precipitationArray2019=precipitationArray2019.reshape(3,5)

print(f"Average Precipitation in Mehr 2019: {precipitationArray2019[0].mean()}")
print(f"Average Precipitation in Aban 2019: {precipitationArray2019[1].mean()}")
print(f"Average Precipitation in Azar 2019: {precipitationArray2019[2].mean()}")

print("\n")


precipitationArray2020=numpy.array(precipitationData2020)
precipitationArray2020=precipitationArray2020.astype(float)
precipitationArray2020=precipitationArray2020.reshape(3,5)

print(f"Average Precipitation in Mehr 2020: {precipitationArray2020[0].mean()}")
print(f"Average Precipitation in Aban 2020: {precipitationArray2020[1].mean()}")
print(f"Average Precipitation in Azar 2020: {precipitationArray2020[2].mean()}")

print("\n")


precipitationArray2021=numpy.array(precipitationData2021)
precipitationArray2021=precipitationArray2021.astype(float)
precipitationArray2021=precipitationArray2021.reshape(3,5)

print(f"Average Precipitation in Mehr 2021: {precipitationArray2021[0].mean()}")
print(f"Average Precipitation in Aban 2021: {precipitationArray2021[1].mean()}")
print(f"Average Precipitation in Azar 2021: {precipitationArray2021[2].mean()}")


averagePrecipitation=numpy.array([
    [precipitationArray2019[0].mean(),precipitationArray2019[1].mean(),precipitationArray2019[2].mean()],
    [precipitationArray2020[0].mean(),precipitationArray2020[1].mean(),precipitationArray2020[2].mean()],
    [precipitationArray2021[0].mean(),precipitationArray2021[1].mean(),precipitationArray2021[2].mean()]
])

print("\n")
print("Average Monthly Precipitation by Year (Mehr, Aban, Azar):")
print(averagePrecipitation)

print("\n")

maximumAveragePrecipitation=averagePrecipitation.max()
maximumAverageLocation=numpy.where(averagePrecipitation==maximumAveragePrecipitation)

print("Maximum Average Precipitation:",maximumAveragePrecipitation)
print("Location:",maximumAverageLocation)


monthNames=["Mehr","Aban","Azar"]

precipitationAverages2019=averagePrecipitation[0]
plt.subplot(1,3,1)
plt.pie(precipitationAverages2019,labels=monthNames,autopct="%1.0f%%")
plt.title("Average Precipitation Distribution - 2019")

precipitationAverages2020=averagePrecipitation[1]
plt.subplot(1,3,2)
plt.pie(precipitationAverages2020,labels=monthNames,autopct="%1.0f%%")
plt.title("Average Precipitation Distribution - 2020")

precipitationAverages2021=averagePrecipitation[2]
plt.subplot(1,3,3)
plt.pie(precipitationAverages2021,labels=monthNames,autopct="%1.0f%%")
plt.title("Average Precipitation Distribution - 2021")

plt.show()

# Maximum average precipitation occurred in Azar 2021.
