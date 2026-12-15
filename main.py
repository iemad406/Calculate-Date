#Import the required libraries
from datetime import datetime
from dateutil.relativedelta import relativedelta
import math as mt
#Read the current date
def readTheCurrentDate():
    return datetime.now().date()

#Standrization the period text
def chekcPeriordValue(period:str)->bool:
    return period in ["week","month","year","day"]

#Normilize the period text
def standardTheText(period:str)->str:
    return period.lower().strip()

#Calculate the previous date
def calculateTheDate(periord:str="day",weekValue:int=1,monthValue:int=1,yearValue:int=1,dayValue:int=1,currRentDate=None,prevCal:bool=True)->str:
    periord=standardTheText(periord)
    if prevCal:
        if chekcPeriordValue(periord):
                if periord=="week":
                    return currRentDate - relativedelta(weeks=weekValue)
                elif periord=="month":
                    return currRentDate - relativedelta(months=monthValue)
                elif periord=="year":
                    return currRentDate - relativedelta(years=yearValue)
                elif periord=="day":
                    return currRentDate - relativedelta(days=dayValue)
        else:
            return "Unexpected value"
    else:
        return currRentDate    

#Get the current day name    
def readTheDayName()->str:
    return datetime.now().strftime("%A")

#Get the day name based on previous date
def getTheDayNameBasedOnDate(prevDate:str)->str:
    return datetime.strptime(prevDate,"%Y-%m-%d").strftime("%A")

#Get the time
def getTheTime()->str:
    return datetime.now().time().strftime("%I:%M:%S %p").split(".")[0]

#Print the result
def printRes(message:str)->None:
    print(message)

#Create simple report the show the outbut
def makeReport(messages:list[str])->None:
    for currMessage in messages:
        printRes(currMessage)

#Number of days betwwen two dates
def numberOfDays(date1,date2)->int:
    return (date1-date2).days

#Calculate the Average of applied application per day
def averageAppliedOfSpecificJobPerday(numberOfApplications:int,numberOfDays:int=1,period:str="day")->int:
    if numberOfDays>0:
        if period=="day":
            return mt.ceil(numberOfApplications / numberOfDays)
        elif period=="minute":
            return mt.ceil(numberOfApplications / (numberOfDays*24*60))
        else:
            return mt.ceil(numberOfApplications / numberOfDays)
    else:
        return numberOfApplications    

#Read number of applications
def readNumberOfApplications(message:str)->int:
    return int(input(message))
if __name__=="__main__":
    cur_date=readTheCurrentDate()
    prevDate=calculateTheDate(periord="month",monthValue=2,currRentDate=cur_date)
    dayName=readTheDayName()
    dayNameBasedOnDate=getTheDayNameBasedOnDate(prevDate=str(prevDate))
    currTime=getTheTime()
    message1=f"The day that the job post posted {dayNameBasedOnDate} & at the date {prevDate}"
    message2=f"The current time to entred the info:{currTime}"
    message3=f"The current date to entred the info:{cur_date}"
    number_of_days=numberOfDays(date1=cur_date,date2=prevDate)
    numberOfApplications=100
    numberOfApplicationPerDay=averageAppliedOfSpecificJobPerday(numberOfApplications=numberOfApplications,numberOfDays=number_of_days)
    message4=f"Number of applications per day applied are:{numberOfApplicationPerDay}"
    printRes(message=f"Number of days are:{number_of_days}")
    makeReport(messages=[message1,message2,message3,message4])