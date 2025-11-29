from services.crud_service import TaskService

class ConsoleApp:
    """Console-based CRUD application"""
    
    def __init__(self):
        self.service = TaskService()
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*50)
        print("      TASK MANAGEMENT SYSTEM - CONSOLE")
        print("="*50)
        print("1. Create New Task")
        print("2. View All Tasks")
        print("3. View Task by ID")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Search by Category")
        print("7. Search by Status")
        print("8. Exit")
        print("="*50)
    
    def create_task(self):
        """Create new task"""
        print("\n--- Create New Task ---")
        try:
            title = input("Enter title: ")
            description = input("Enter description: ")
            category = input("Enter category (e.g., Work, Personal, Study): ")
            priority = input("Enter priority (low/medium/high): ")
            
            task = self.service.create(title, description, category, priority)
            print(f"\n✓ Task created successfully! ID: {task.task_id}")
            print(task)
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def view_all_tasks(self):
        """View all tasks"""
        print("\n--- All Tasks ---")
        tasks = self.service.get_all()
        
        if not tasks:
            print("No tasks found.")
            return
        
        print(f"\nTotal tasks: {len(tasks)}\n")
        for task in tasks:
            print(f"ID: {task.task_id}")
            print(f"Title: {task.title}")
            print(f"Description: {task.description}")
            print(f"Category: {task.category}")
            print(f"Priority: {task.priority}")
            print(f"Status: {task.status}")
            print(f"Created: {task.created_at}")
            print("-" * 50)
    
    def view_task_by_id(self):
        """View task by ID"""
        print("\n--- View Task by ID ---")
        try:
            task_id = int(input("Enter task ID: "))
            task = self.service.get_by_id(task_id)
            
            if task:
                print("\nTask Details:")
                print(f"ID: {task.task_id}")
                print(f"Title: {task.title}")
                print(f"Description: {task.description}")
                print(f"Category: {task.category}")
                print(f"Priority: {task.priority}")
                print(f"Status: {task.status}")
                print(f"Created: {task.created_at}")
            else:
                print(f"\n✗ Task with ID {task_id} not found.")
        except ValueError:
            print("\n✗ Invalid ID. Please enter a number.")
    
    def update_task(self):
        """Update task"""
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
            task = self.service.get_by_id(task_id)
            
            if not task:
                print(f"\n✗ Task with ID {task_id} not found.")
                return
            
            print("\nCurrent task details:")
            print(task)
            print("\nLeave blank to keep current value")
            
            title = input(f"New title [{task.title}]: ").strip()
            description = input(f"New description [{task.description}]: ").strip()
            category = input(f"New category [{task.category}]: ").strip()
            priority = input(f"New priority [{task.priority}]: ").strip()
            status = input(f"New status [{task.status}]: ").strip()
            
            updated_task = self.service.update(
                task_id,
                title=title or None,
                description=description or None,
                category=category or None,
                priority=priority or None,
                status=status or None
            )
            
            print("\n✓ Task updated successfully!")
            print(updated_task)
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def delete_task(self):
        """Delete task"""
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
            task = self.service.get_by_id(task_id)
            
            if not task:
                print(f"\n✗ Task with ID {task_id} not found.")
                return
            
            print("\nTask to delete:")
            print(task)
            confirm = input("\nAre you sure? (yes/no): ").lower()
            
            if confirm == 'yes':
                if self.service.delete(task_id):
                    print("\n✓ Task deleted successfully!")
                else:
                    print("\n✗ Failed to delete task.")
            else:
                print("\n✗ Deletion cancelled.")
        except ValueError:
            print("\n✗ Invalid ID. Please enter a number.")
    
    def search_by_category(self):
        """Search tasks by category"""
        print("\n--- Search by Category ---")
        category = input("Enter category: ")
        tasks = self.service.search_by_category(category)
        
        if tasks:
            print(f"\nFound {len(tasks)} task(s) in category '{category}':\n")
            for task in tasks:
                print(task)
        else:
            print(f"\nNo tasks found in category '{category}'.")
    
    def search_by_status(self):
        """Search tasks by status"""
        print("\n--- Search by Status ---")
        status = input("Enter status (pending/in_progress/completed): ")
        tasks = self.service.search_by_status(status)
        
        if tasks:
            print(f"\nFound {len(tasks)} task(s) with status '{status}':\n")
            for task in tasks:
                print(task)
        else:
            print(f"\nNo tasks found with status '{status}'.")
    
    def run(self):
        """Main application loop"""
        while True:
            self.display_menu()
            try:
                choice = input("\nEnter your choice (1-8): ").strip()
                
                if choice == '1':
                    self.create_task()
                elif choice == '2':
                    self.view_all_tasks()
                elif choice == '3':
                    self.view_task_by_id()
                elif choice == '4':
                    self.update_task()
                elif choice == '5':
                    self.delete_task()
                elif choice == '6':
                    self.search_by_category()
                elif choice == '7':
                    self.search_by_status()
                elif choice == '8':
                    print("\n👋 Thank you for using Task Management System!")
                    break
                else:
                    print("\n✗ Invalid choice. Please enter 1-8.")
            except KeyboardInterrupt:
                print("\n\n👋 Application terminated by user.")
                break
            except Exception as e:
                print(f"\n✗ Unexpected error: {e}")

if __name__ == "__main__":
    app = ConsoleApp()
    app.run()