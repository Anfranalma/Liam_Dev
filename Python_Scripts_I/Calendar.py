import datetime

#set up the constants
DAYS = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
MONTHS = ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')

print('Calendar maker, by Myself')

while True: #loop to get a year from the user
    print('Enter the year for the calendar: ')
    response = input("> ")

    if response.isdecimal() and int(response)>0:
        year=int(response)
        break

    print('Pleae enter a numerid year, like 2023.')
    continue

while True: #loop to get a month from the user
    print('Enter the month for the calendar:, 1-12:')
    response = input("> ")

    if not response.isdecimal():
        print("Pleae a a numerical month, like 3 for march.")
        continue

    month = int(response)
    if 1 <= month <= 12:
        break
    
    print("Please enter a number from 1 to 12.")

def getCalendar(year, month):
    calText = '' #callText will contian the string of our calendar

    #Put the month and the year at the top of the calendar
    calText += (' '*34 )+ MONTHS[month-1] + ' ' + str(year) + '\n'
    #add the days of the week labels to the calendar
    #(!) Try changin this to abbreviateion: SUN, MON, TUE, WED, THU, FRI, SAT, ETC
    calText+='...Sunday.....Monday.....Tuesday...Wednesday...Thursday...Friday....Saturday\n'

    #The  horiozontal like string that separte weeks:
    weekSeparator = ('+----------+----------+----------+----------+----------+----------+----------+')+('\n')

    #The blank row that have 10 spaces in beteen the | separators:
    blankRow = ('|          ')*7 + '+\n' 

    #Get the first dat in the month. (The dattime module handles all 
    #the complidated calendar stuff for us here.   

    currentDate = datetime.date(year, month, 1)

    #Rollbak currrentDate until it is sunday. (weekday() returns 6
    # for sudnay no 0

    while currentDate.weekday() != 6:
        currentDate -= datetime.timedelta(days=1)

    while True:
        calText += weekSeparator
        calText += blankRow

        #dayNumberRow is the row with the day number labels:
        dayNumberRow = ''
        for i in range(7):
            dayNumberLabel = str(currentDate.day).rjust(2)
            dayNumberRow += '|' + dayNumberLabel + (' '*8)
            currentDate += datetime.timedelta(days=1) #Go to the next day
        dayNumberRow += '|\n' #Add a vertical line after sunday

        #Add the day number row and 3 blank rosws to the caendar text.
        calText += dayNumberRow
        for i in range(3):
            calText += blankRow

        if currentDate.month != month:
            break
    #ADd the horizontal line at the very bottom of the calendar
    calText += weekSeparator
    return calText

calText = getCalendar(year, month)
print(calText)

#Save the calendar to a text file:
calendarFilename = 'calendar_{}-{}.txt'.format(month,year)
with open(calendarFilename, 'w') as fileObj:
    fileObj.write(calText)

print('Saved to '+calendarFilename)