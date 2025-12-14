from linkedqueue import LinkedQueue
from process import Process
from stack import LinkedStack

class scheduler:
    def __init__(self):
        self.queue=LinkedQueue()

    def START_process(self, processname):
        new=Process(processname) #makes a process w the name given
        self.queue.enqueue(new) #adds it to the queue
        print(f'{processname} added to queue') #prints log message

    def CALL_process(self, functionname):
        frontQ=self.queue.peek_front() #finds the front/whatever is getting done
        frontQ.Call(functionname) #does call for this process
        print(f'{frontQ.name} calls{functionname.name}') #log message
        self.queue.enqueue(self.queue.dequeue()) #puts whatever just did something at the back of the queue

    def RETURN_process(self):
        frontQ=self.queue.peek_front() #finds the front/whatever is getting done
        popped=frontQ.Return()
        if frontQ.callstack.is_empty() is False:
            print(f' {frontQ} has {popped} return') #log message
            self.queue.enqueue(self.queue.dequeue()) #puts whatever just did something at the back of the q
        else:
            print(f'{frontQ} returns from main')#log message
            print(f'{frontQ} Process ended')#log message
            self.queue.dequeue() #deletes the process that has nothing else in it from the queue

    def RAISE_process(self):
        frontQ=self.queue.peek_front() #finds the front/whatever is getting done
        topP=frontQ.callstack.peek() #finds the top node on the process stack
        print(f'{frontQ} has {topP} raise an exception')#log message
        e_handling=False 
        while e_handling is False: #exception handling loop for raise
            if frontQ.Raise() is False:
                if frontQ.callstack.is_empty() is False and topP.name != "main": #if not empty and the top one isn't main:
                    print(f'{frontQ.name} pops {topP} off for unhandled exception')  #log message
                    topP=frontQ.callstack.peek() #re-finds the top node on the process stack
                else:
                    print(f'{frontQ.name} pops main')#log message
                    print(f'{frontQ.name} process ended')#log message
                    self.queue.dequeue() #deletes the process that has nothing else in it from the queue
                    frontQ=self.queue.peek_front() #re-finds the front/whatever is getting done
                    topP=frontQ.callstack.peek() #re-finds the top node on the process stack
            else:
                print(f'{frontQ.name} has {topP} handle the exception and keep running')#log message
                topP=frontQ.callstack.peek() #re-finds the top node on the process stack
                e_handling=True #breaks the loop
