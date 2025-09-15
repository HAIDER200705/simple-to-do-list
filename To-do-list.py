print('hello and welcome to my to do list you can use it to manage your tasks here')
tasks = []

def make():
    task = input('enter your task here:\n')
    tasks.append(task)
def delete():
    index = 0
    for i in tasks:
        
        print(f'{index+1}- {i}')
        index+=1
    remove = int(input('what task you would like to remove("its number")'))
    if remove <= len(tasks): 
        tasks.remove(tasks[remove-1])
        print('task removed')
    else:
         print('use suitable index for tasks')
    
def show():
    index = 0
    for i in tasks:
        print(f'{index+1}- {i}')
        index+=1
    
def task_completed():
    pass
def main():
    
    q = input('if you want to exit type exit or press anything to continue')
    while q != 'exit': 
   
        choice = input('''what would you like
                       make a task (press make)
                       show tasks (press show)
                       delete a task (press delete)\n ''').lower()
        if choice == 'make':
            make()
        elif choice == 'show':
            if len(tasks)<1:
                    print('invalid choice there are no tasks here')
                    continue
            show()
            
            
        elif choice == 'delete':
                if len(tasks)<1:
                    print('invalid choice there are no tasks')
                    continue
                delete()
        else:
             print('invalid choice press one of the choices only (make)/ (show)/ (delete)')
        q = input('if you want to exit type exit or press anything to continue')
    
    print('thanks for trying my code!')
main()
