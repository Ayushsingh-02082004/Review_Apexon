import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from datetime import datetime
import io



class WeatherService:
    def __init__(self):
        dates = pd.date_range(end = datetime.today(),periods=30)
    
        temps = np.random.normal(loc = 38.0 , scale = 3.0 , size = 30).round(1)

        self.df = pd.DataFrame({"Date" : dates , "Temperature": temps})

    
    def get_all_data(self):
        return self.df.to_dict(orient="records")
    

    def get_stats(self):
        avg_temp = self.df["Temperature"].mean()
        hottest_day = self.df.loc[self.df["Temperature"].idxmax()]
        coldest_day = self.df.loc[self.df["Temperature"].idxmin()]

        return{
            "average_temperature" : round(avg_temp , 2),
            "hottest_day":{
                "date": hottest_day["Date"].strftime("%Y-%m-%d"),
                "temperature": hottest_day["Temperature"]
            },
            "coldest_day":{
                "date":coldest_day["Date"].strftime("%Y-%m-%d"),
                "temperature": coldest_day["Temperature"]
            }
        }
    

    def generate_plot(self):

        plt.figure(figsize=(10,5))
        plt.plot(self.df["Date"] , self.df["Temperature"] , marker = 'o' , label = "Daily Temp")

        hottest_row = self.df.loc[self.df["Temperature"].idxmax()]
        coldest_row = self.df.loc[self.df["Temperature"].idxmin()]

        plt.scatter(hottest_row["Date"] , hottest_row["Temperature"] , color = "red" , s = 150 , label = "hotteest"   )
        plt.scatter(coldest_row["Date"] ,  coldest_row["Temperature"] , color = "blue" , s = 150 , label = "Coldest" )


        plt.title("30 day temp chart")
        plt.xlabel("Date")
        plt.ylabel("Temperature in cel")
        plt.legend()
        plt.grid(True , linestyle = "--" , alpha = 0.6)


        buffer = io.BytesIO()
        plt.savefig(buffer  , format = "png")
        buffer.seek(0)
        plt.close()

        return buffer