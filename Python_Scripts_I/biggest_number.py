import calendar

def that(yy,mm,dd):
    print(calendar.month(yy,mm,dd))

yy = int(input('Year?'))
mm  = int(input('Month?'))
dd  = int(input('Day?'))

that(yy,mm,dd)
