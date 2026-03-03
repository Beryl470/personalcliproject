import argparse
from rich import print
from utils.storage import load_data, save_data
from models.user import User
from models.project import Project
from models.task import Task

users = load_data()

def add_user(args):
    try:
        user = User(args.name, args.email)
        users.append(user)
        save_data(users)
        print(f"[green]User {args.name} added successfully![/green]")
    except ValueError as e:
        print(f"[red]{e}[/red]")

def list_projects(args):
    for user in users:
        if user.name == args.user:
            for project in user.projects:
                print(project)

def add_project(args):
    for user in users:
        if user.name == args.user:
            project = Project(args.title, args.description, args.due_date)
            user.add_project(project)
            save_data(users)
            print(f"[green]Project '{args.title}' added to {args.user}[/green]")
            return
    print("[red]User not found[/red]")

def add_task(args):
    for user in users:
        for project in user.projects:
            if project.title == args.project:
                task = Task(args.title, assigned_to=args.assigned_to)
                project.add_task(task)
                save_data(users)
                print(f"[green]Task '{args.title}' added to project '{args.project}'[/green]")
                return
    print("[red]Project not found[/red]")

def complete_task(args):
    for user in users:
        for project in user.projects:
            if project.title == args.project:
                if project.complete_task(args.task_id):
                    save_data(users)
                    print(f"[green]Task {args.task_id} completed![/green]")
                    return
    print("[red]Task not found[/red]")

def main():
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Add-user
    user_parser = subparsers.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)
    user_parser.set_defaults(func=add_user)

    # List-projects
    list_parser = subparsers.add_parser("list-projects")
    list_parser.add_argument("--user", required=True)
    list_parser.set_defaults(func=list_projects)

    # Add-project
    project_parser = subparsers.add_parser("add-project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", required=True)
    project_parser.add_argument("--due_date", required=True)
    project_parser.set_defaults(func=add_project)

    # Add-task
    task_parser = subparsers.add_parser("add-task")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.add_argument("--assigned_to", required=True)
    task_parser.set_defaults(func=add_task)

    # Complete-task
    complete_parser = subparsers.add_parser("complete-task")
    complete_parser.add_argument("--project", required=True)
    complete_parser.add_argument("--task_id", type=int, required=True)
    complete_parser.set_defaults(func=complete_task)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()