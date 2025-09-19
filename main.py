from tkinter import *
from tkinter import messagebox as mb
import requests
from datetime import datetime

root = Tk()
root.title('Weather App')
root.configure(bg='royal blue1')
root.geometry('700x550')

#function
def get_weather():
    city_name = city_input.get()
    api_key = 'bcd0eb499a3ca8e7d8107453704f1caf'
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric'
    
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind = data['wind']['speed'] * 3.6
        epoch_time = data['dt']
        date_time = datetime.fromtimestamp(epoch_time)
        desc = data['weather'][0]['description']
        cloudy = data['clouds']['all']

        timelabel.config(text=str(date_time))

        # Clear old values before inserting
        clear_fields()

        temp_field.insert(0, f"{temp:.2f} °C")
        pressure_field.insert(0, f"{pressure} hPa")
        humid_field.insert(0, f"{humidity} %")
        wind_field.insert(0, f"{wind:.2f} km/h")
        cloud_field.insert(0, f"{cloudy} %")
        desc_field.insert(0, desc.capitalize())
    else:
        mb.showerror("Error", 'City not found. Enter a valid City name')
        city_input.delete(0, END)

def clear_fields():
    """Clear all entry fields."""
    temp_field.delete(0, END)
    pressure_field.delete(0, END)
    humid_field.delete(0, END)
    wind_field.delete(0, END)
    cloud_field.delete(0, END)
    desc_field.delete(0, END)

def reset_all():
    """Reset everything including city input."""
    city_input.delete(0, END)
    timelabel.config(text=" ")
    clear_fields()


# Label widgets
title = Label(root, text='Weather Detection and Forecast', fg='yellow', bg='royal blue1', font=('bold', 16))
label1 = Label(root, text='Enter a city Name:', font=('bold', 13), bg='royal blue1')
city_input = Entry(root, width=25, fg='red2', font=12, relief=GROOVE)
timelabel = Label(root, text=' ', bg='royal blue1', font=('bold', 14), fg='yellow')

# Button widgets
btn_submit = Button(root, text='Get Weather', width=10, font=12, bg='lime green', command=get_weather)
btn_forecast = Button(root, text='Weather forecast', width=14, font=12, bg='lime green', command=None)  # to implement later
btn_reset = Button(root, text='Reset', font=12, bg='lime green', command=reset_all)

# Weather detail labels
label2 = Label(root, text='Temperature: ', font=('bold', 13), bg='royal blue1')
label3 = Label(root, text='Pressure: ', font=('bold', 13), bg='royal blue1')
label4 = Label(root, text='Humidity: ', font=('bold', 13), bg='royal blue1')
label5 = Label(root, text='Wind: ', font=('bold', 13), bg='royal blue1')
label6 = Label(root, text='Cloudiness:', font=('bold', 13), bg='royal blue1')
label7 = Label(root, text='Description:', font=('bold', 13), bg='royal blue1')

# Weather detail fields (entry widgets)
temp_field = Entry(root, width=24, font=11)
pressure_field = Entry(root, width=24, font=11)
humid_field = Entry(root, width=24, font=11)
wind_field = Entry(root, width=24, font=11)
cloud_field = Entry(root, width=24, font=11)
desc_field = Entry(root, width=24, font=11)

# Place widgets on grid
title.grid(row=0, column=1, padx=10, pady=10)
label1.grid(row=1, column=0, padx=10, pady=10)
timelabel.grid(row=1, column=2)
city_input.grid(row=1, column=1, padx=5, pady=5)

btn_submit.grid(row=2, column=1, pady=5)
btn_forecast.grid(row=2, column=2, pady=5)
btn_reset.grid(row=9, column=1, pady=5)

# Weather info labels
label2.grid(row=3, column=0, padx=10, pady=10, sticky='W')
label3.grid(row=4, column=0, padx=10, pady=10, sticky='W')
label4.grid(row=5, column=0, padx=10, pady=10, sticky='W')
label5.grid(row=6, column=0, padx=10, pady=10, sticky='W')
label6.grid(row=7, column=0, padx=10, pady=10, sticky='W')
label7.grid(row=8, column=0, padx=10, pady=10, sticky='W')

# Weather info fields
temp_field.grid(row=3, column=1, padx=5, pady=5)
pressure_field.grid(row=4, column=1, padx=5, pady=5)
humid_field.grid(row=5, column=1, padx=5, pady=5)
wind_field.grid(row=6, column=1, padx=5, pady=5)
cloud_field.grid(row=7, column=1, padx=5, pady=5)
desc_field.grid(row=8, column=1, padx=5, pady=5)

root.mainloop()
