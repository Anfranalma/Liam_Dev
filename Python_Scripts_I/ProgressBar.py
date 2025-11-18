"""Progress bar simulation"""

import random, time
#BAR = chr(9618)
BAR = chr(9619)
#BAR = chr(9608)

def main():
    print('Progress bar simulation')
    bytesDownloaded = 0
    donwloadSize = 4096
    while bytesDownloaded < donwloadSize:
        #Download a random amount of bytes
        bytesDownloaded += random.randint(1, 100)

        #Get the progress bar string for this amount of progress:
        barStr = getProgressBar(bytesDownloaded, donwloadSize)

        #Print string to the scree:
        print(barStr, end='', flush=True)

        time.sleep(0.2) #Pause for a little bit
        #print backspaces to movethe text cursor to the line's start
        print('\b' *len(barStr), end='', flush=True)

def getProgressBar(progress, total, barWidth = 40):
    """Return a string that represents a progress bar that has barWidth"""
    progressBar = ''
    progressBar += '[' #Create the left of the progress bar

    #Make sure that the amount of progress is between 0 and total:
    if progress > total:
        progress = total
    if progress < 0:
        progress =0

    #Calculate the number of bars to display
    numberOfBars = int((progress / total ) * barWidth)

    progressBar += BAR * numberOfBars #Add a progress bar
    progressBar += ' ' * (barWidth-numberOfBars)
    progressBar += ']' #Add the right of the progress bar

    #Calculate the porcentage complete
    percentComplete = round(progress / total * 100, 1)
    progressBar += ' ' + str(percentComplete) + '% ' #add percent

    #Add the numbers:
    progressBar +='' + str(progress) + '/' + str(total)

    return progressBar

if __name__ == '__main__':
    main()
        