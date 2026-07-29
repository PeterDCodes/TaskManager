#Basic task from Asyncio
'''
Objective is to create a listener that reads in command line input. Input will be the task name
The task doer will print "I have a new task - name"
When told "task" will print list of tasks
'''
import asyncio
#A coroutine is like the recipe or blueprint for what needs to be done
#A task is the actual instance of that recipe being carried out
# The event loop is the scheduler that runs and switches between tasks


#Things needed in my app
#The listener is responisble for recieving input and commnds to give to the manager
#The manager is responsible for executing instructions from the listener


from Manager import Manager

async def main():

    #Create and start the task manager
    manager = Manager()
    await manager.start_manager()


if __name__ == '__main__':
    asyncio.run(main()) #must be used to run the enrtry point of main