# ==============================================================================
# DEADLINE CRUNCH PLANNER - MILESTONE 2 (FINAL PROJECT)
# Course: Computational Thinking and Programming (2026CSAE100)
# Team: Adarsh Badyal, Deepak Saini, Ankur Bhardwaj, Yuvraj Kataria, Tejus Arora
# ==============================================================================

import csv
import os
from datetime import datetime

DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
DAY_SHORT = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

TASK_FILE = 'deadline_tasks.csv'
REPORT_FILE = 'weekly_report.txt'

MAX_TASKS = 100
MIN_HOURS = 1
MAX_HOURS = 15
MIN_IMPORTANCE = 1
MAX_IMPORTANCE = 5

OVERLOAD_TASK_LIMIT = 3
OVERLOAD_HOUR_LIMIT = 8

TASK_HEADERS = ['name', 'subject', 'day', 'hours', 'importance', 'completed']


# --- DISPLAY HELPERS ---

def get_line_width():
    return 62

def print_line():
    print('-' * get_line_width())

def print_double_line():
    print('=' * get_line_width())

def show_title():
    print()
    print_double_line()
    print('                   DEADLINE CRUNCH PLANNER')
    print_double_line()
    print('        Plan your week. Beat the crunch. Stay on track.')
    print_double_line()

def show_welcome():
    show_title()
    print('\nWelcome to Deadline Crunch Planner!')
    print('Organise weekly assignments, detect overloaded days, and')
    print('discover which task to start first based on priority scores.\n')

def pause():
    input('\nPress Enter to return to the menu...')

def show_menu():
    print_line()
    print('MAIN MENU')
    print_line()
    print(' 1. Add a new task')
    print(' 2. View all tasks')
    print(' 3. View tasks for a specific day')
    print(' 4. View pending tasks only')
    print(' 5. View completed tasks only')
    print(' 6. Update an existing task')
    print(' 7. Delete a task')
    print(' 8. Mark a task as completed')
    print(' 9. Check overloaded days')
    print('10. Suggest overload reschedule')
    print('11. View priority ranking')
    print('12. Get recommended work order')
    print('13. View subject-wise workload')
    print('14. View weekly summary')
    print('15. Search tasks by keyword')
    print('16. Save tasks to CSV file')
    print('17. Load tasks from CSV file')
    print('18. Generate weekly report (TXT)')
    print('19. Load sample demo tasks (for quick testing)')
    print(' 0. Save and Exit')
    print_line()


# --- INPUT VALIDATION HELPERS ---

def get_non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != '':
            return value
        print('  Input cannot be empty. Please try again.')

def get_integer(prompt, low, high):
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if low <= number <= high:
                return number
            print('  Please enter a number between', low, 'and', high)
        except ValueError:
            print('  Invalid input. Please enter a whole number.')

def get_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer == 'yes' or answer == 'y':
            return True
        if answer == 'no' or answer == 'n':
            return False
        print('  Please enter yes or no.')

def get_day():
    print('\nSelect the due day:')
    index = 0
    while index < len(DAYS):
        print(' ', index + 1, '-', DAYS[index], '(' + DAY_SHORT[index] + ')')
        index = index + 1
    choice = get_integer('Enter day number (1-7): ', 1, 7)
    return choice - 1

def get_hours():
    return get_integer('Estimated hours needed (1-15): ', MIN_HOURS, MAX_HOURS)

def get_importance():
    print('\nImportance scale: 1=Very Low, 2=Low, 3=Medium, 4=High, 5=Very High')
    return get_integer('Enter importance (1-5): ', MIN_IMPORTANCE, MAX_IMPORTANCE)


# --- TASK CRUD OPERATIONS ---

def create_task(name, subject, day, hours, importance, completed=False):
    return {
        'name': name,
        'subject': subject,
        'day': day,
        'hours': hours,
        'importance': importance,
        'completed': completed
    }

def collect_task_details():
    print('\nENTER NEW TASK DETAILS')
    print_line()
    name = get_non_empty_text('Task name: ')
    subject = get_non_empty_text('Subject: ')
    day = get_day()
    hours = get_hours()
    importance = get_importance()
    return create_task(name, subject, day, hours, importance)

def add_task(tasks):
    if len(tasks) >= MAX_TASKS:
        print('Task limit reached (maximum', MAX_TASKS, 'tasks).')
        return
    task = collect_task_details()
    tasks.append(task)
    print('\nTask added successfully!')
    print('  Task:', task['name'], '| Subject:', task['subject'], '| Due:', DAYS[task['day']])

def format_status(task):
    if task['completed']:
        return 'Completed'
    return 'Pending'

def display_task(task, number):
    print_line()
    print('Task #      :', number)
    print('Name        :', task['name'])
    print('Subject     :', task['subject'])
    print('Due Day     :', DAYS[task['day']], '(' + DAY_SHORT[task['day']] + ')')
    print('Hours       :', task['hours'], 'hrs')
    print('Importance  :', task['importance'], '/ 5')
    print('Status      :', format_status(task))

def view_all_tasks(tasks):
    print('\nALL SCHEDULED TASKS')
    if len(tasks) == 0:
        print('No tasks have been added yet.')
        return
    index = 0
    while index < len(tasks):
        display_task(tasks[index], index + 1)
        index = index + 1
    print_line()
    print('Total tasks:', len(tasks))

def view_tasks_by_day(tasks):
    day = get_day()
    found = 0
    print('\nTASKS DUE ON', DAYS[day].upper())
    index = 0
    while index < len(tasks):
        if tasks[index]['day'] == day:
            display_task(tasks[index], index + 1)
            found = found + 1
        index = index + 1
    print_line()
    if found == 0:
        print('No tasks are due on', DAYS[day] + '.')
    else:
        print('Total tasks due on', DAYS[day] + ':', found)

def show_tasks_with_status(tasks, completed_value):
    heading = 'COMPLETED TASKS' if completed_value else 'PENDING TASKS'
    print('\n' + heading)
    found = 0
    index = 0
    while index < len(tasks):
        if tasks[index]['completed'] == completed_value:
            display_task(tasks[index], index + 1)
            found = found + 1
        index = index + 1
    print_line()
    if found == 0:
        print('No matching tasks found.')
    else:
        print('Total:', found)

def choose_task_index(tasks):
    if len(tasks) == 0:
        print('There are no tasks available.')
        return -1
    view_all_tasks(tasks)
    choice = get_integer('\nEnter task number: ', 1, len(tasks))
    return choice - 1

def update_task(tasks):
    index = choose_task_index(tasks)
    if index == -1:
        return
    task = tasks[index]
    print('\nSelected task:', task['name'])
    print('1. Change task name   2. Change subject   3. Change due day')
    print('4. Change hours       5. Change importance 0. Cancel')
    choice = get_integer('Choose what to update: ', 0, 5)
    if choice == 1:
        task['name'] = get_non_empty_text('New task name: ')
    elif choice == 2:
        task['subject'] = get_non_empty_text('New subject: ')
    elif choice == 3:
        task['day'] = get_day()
    elif choice == 4:
        task['hours'] = get_hours()
    elif choice == 5:
        task['importance'] = get_importance()
    else:
        print('Update cancelled.')
        return
    print('Task updated successfully!')

def delete_task(tasks):
    index = choose_task_index(tasks)
    if index == -1:
        return
    task_name = tasks[index]['name']
    if get_yes_no('Are you sure you want to delete "' + task_name + '"? (yes/no): '):
        del tasks[index]
        print('Task deleted successfully.')
    else:
        print('Delete cancelled.')

def mark_task_completed(tasks):
    index = choose_task_index(tasks)
    if index == -1:
        return
    if tasks[index]['completed']:
        print('This task is already marked as completed.')
        return
    tasks[index]['completed'] = True
    print('Task "' + tasks[index]['name'] + '" marked as completed!')

def search_tasks(tasks):
    if len(tasks) == 0:
        print('No tasks available to search.')
        return
    keyword = get_non_empty_text('Enter task name or subject keyword: ').lower()
    found = 0
    print('\nSEARCH RESULTS FOR "' + keyword.upper() + '"')
    index = 0
    while index < len(tasks):
        name_match = keyword in tasks[index]['name'].lower()
        subject_match = keyword in tasks[index]['subject'].lower()
        if name_match or subject_match:
            display_task(tasks[index], index + 1)
            found = found + 1
        index = index + 1
    print_line()
    if found == 0:
        print('No task matched your search.')
    else:
        print('Matching tasks found:', found)


# --- COMPUTATIONAL FEATURE 1: OVERLOAD DETECTION & RESCHEDULE ADVISOR ---

def calculate_day_load(tasks, day):
    count = 0
    total_hours = 0
    index = 0
    while index < len(tasks):
        task = tasks[index]
        if task['day'] == day and not task['completed']:
            count = count + 1
            total_hours = total_hours + task['hours']
        index = index + 1
    return count, total_hours

def is_day_overloaded(task_count, total_hours):
    if task_count >= OVERLOAD_TASK_LIMIT or total_hours >= OVERLOAD_HOUR_LIMIT:
        return True
    return False

def detect_overloads(tasks):
    print('\nWEEKLY OVERLOAD CHECK')
    print_line()
    overloaded_count = 0
    day = 0
    while day < 7:
        count, hours = calculate_day_load(tasks, day)
        print(DAYS[day].ljust(10), ':', count, 'pending tasks |', hours, 'hours')
        if is_day_overloaded(count, hours):
            print('   [!] ALERT: Overloaded day (limit: < 3 tasks and < 8 hrs)')
            overloaded_count = overloaded_count + 1
        else:
            print('   [OK] Status: Within safe workload limits')
        day = day + 1
    print_line()
    if overloaded_count == 0:
        print('Good news! No overloaded days were detected.')
    else:
        print('Total overloaded days detected:', overloaded_count)
    return overloaded_count

def get_overloaded_days(tasks):
    result = []
    day = 0
    while day < 7:
        count, hours = calculate_day_load(tasks, day)
        if is_day_overloaded(count, hours):
            result.append(day)
        day = day + 1
    return result

def find_lightest_day_before(tasks, target_day):
    best_day = -1
    lowest_hours = 999
    day = 0
    while day < target_day:
        count, hours = calculate_day_load(tasks, day)
        if count < OVERLOAD_TASK_LIMIT and hours < lowest_hours:
            lowest_hours = hours
            best_day = day
        day = day + 1
    return best_day

def suggest_overload_reschedule(tasks):
    print('\nOVERLOAD RESCHEDULE ADVISOR')
    print_line()
    overloaded = get_overloaded_days(tasks)
    if len(overloaded) == 0:
        print('No overloaded days found. Your week is well balanced!')
        return
    idx = 0
    while idx < len(overloaded):
        busy_day = overloaded[idx]
        light_day = find_lightest_day_before(tasks, busy_day)
        print('Overloaded Day:', DAYS[busy_day])
        if light_day != -1:
            print('  Suggestion: Start one', DAYS[busy_day], 'task earlier on', DAYS[light_day] + '.')
        else:
            print('  Suggestion: Split tasks into smaller daily sessions starting today.')
        idx = idx + 1
    print_line()


# --- COMPUTATIONAL FEATURE 2: PRIORITY SCORING & RANKING ---

def calculate_priority(task):
    return (task['importance'] * 2) + (7 - task['day'])

def get_priority_label(score):
    if score >= 15:
        return 'Critical'
    elif score >= 12:
        return 'High'
    elif score >= 9:
        return 'Medium'
    else:
        return 'Normal'

def get_ranked_tasks(tasks):
    pending = []
    index = 0
    while index < len(tasks):
        if not tasks[index]['completed']:
            task_copy = tasks[index].copy()
            task_copy['score'] = calculate_priority(task_copy)
            pending.append(task_copy)
        index = index + 1

    # Nested loop selection sort (highest score first)
    i = 0
    while i < len(pending):
        j = i + 1
        while j < len(pending):
            if pending[j]['score'] > pending[i]['score']:
                temp = pending[i]
                pending[i] = pending[j]
                pending[j] = temp
            j = j + 1
        i = i + 1
    return pending

def view_priority_ranking(tasks):
    ranked = get_ranked_tasks(tasks)
    print('\nPRIORITY RANKING (PENDING TASKS)')
    print_line()
    if len(ranked) == 0:
        print('There are no pending tasks to rank.')
        return
    index = 0
    while index < len(ranked):
        task = ranked[index]
        label = get_priority_label(task['score'])
        print(str(index + 1) + '.', task['name'], '(' + task['subject'] + ')')
        print('   Due:', DAYS[task['day']], '| Hours:', task['hours'], '| Score:', task['score'], '[' + label + ']')
        index = index + 1
    print_line()

def recommend_work_order(tasks):
    ranked = get_ranked_tasks(tasks)
    print('\nRECOMMENDED WORK ORDER')
    print_line()
    if len(ranked) == 0:
        print('All tasks are completed! Nothing pending.')
        return
    top = ranked[0]
    print('>>> START THIS FIRST <<<')
    print('Task          :', top['name'], '(' + top['subject'] + ')')
    print('Due Day       :', DAYS[top['day']])
    print('Estimated Time:', top['hours'], 'hours')
    print('Priority Score:', top['score'], '(' + get_priority_label(top['score']) + ')')
    print('\nFull Recommended Sequence:')
    index = 0
    while index < len(ranked):
        item = ranked[index]
        print(' ', str(index + 1) + '.', item['name'], '| Due:', DAY_SHORT[item['day']], '| Score:', item['score'])
        index = index + 1
    print_line()


# --- COMPUTATIONAL FEATURE 3: WEEKLY & SUBJECT ANALYTICS ---

def count_completed(tasks):
    total = 0
    for task in tasks:
        if task['completed']:
            total = total + 1
    return total

def count_pending(tasks):
    total = 0
    for task in tasks:
        if not task['completed']:
            total = total + 1
    return total

def total_pending_hours(tasks):
    total = 0
    for task in tasks:
        if not task['completed']:
            total = total + task['hours']
    return total

def find_highest_importance_task(tasks):
    selected = None
    for task in tasks:
        if task['completed']:
            continue
        if selected is None or task['importance'] > selected['importance']:
            selected = task
    return selected

def find_busiest_day(tasks):
    busiest_day = None
    highest_count = 0
    day = 0
    while day < 7:
        count, hours = calculate_day_load(tasks, day)
        if count > highest_count:
            highest_count = count
            busiest_day = day
        day = day + 1
    return busiest_day, highest_count

def view_subject_workload(tasks):
    print('\nSUBJECT-WISE WORKLOAD BREAKDOWN')
    print_line()
    if len(tasks) == 0:
        print('No tasks available.')
        return
    subjects = []
    for task in tasks:
        if task['subject'] not in subjects:
            subjects.append(task['subject'])
    for subj in subjects:
        total_tasks = 0
        pending_hrs = 0
        for task in tasks:
            if task['subject'] == subj:
                total_tasks = total_tasks + 1
                if not task['completed']:
                    pending_hrs = pending_hrs + task['hours']
        print(subj.ljust(18), ':', total_tasks, 'tasks |', pending_hrs, 'pending hours')
    print_line()

def weekly_summary(tasks):
    print('\nWEEKLY SUMMARY')
    print_line()
    total = len(tasks)
    completed = count_completed(tasks)
    pending = count_pending(tasks)
    hours = total_pending_hours(tasks)
    completion_rate = round((completed / total) * 100, 1) if total > 0 else 0.0
    print('Total tasks        :', total)
    print('Completed tasks    :', completed)
    print('Pending tasks      :', pending)
    print('Pending work hours :', hours, 'hrs')
    print('Completion rate    :', completion_rate, '%')

    busiest_day, busiest_count = find_busiest_day(tasks)
    if busiest_day is not None:
        print('Busiest day        :', DAYS[busiest_day], '(' + str(busiest_count) + ' pending tasks)')
    else:
        print('Busiest day        : None')

    important_task = find_highest_importance_task(tasks)
    if important_task is not None:
        print('Top priority task  :', important_task['name'], '(Importance:', str(important_task['importance']) + '/5)')
    else:
        print('Top priority task  : None')
    print_line()


# --- FILE STORAGE (CSV) & AUTOMATIC REPORT GENERATION (TXT) ---

def save_tasks(tasks):
    try:
        with open(TASK_FILE, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=TASK_HEADERS)
            writer.writeheader()
            for task in tasks:
                writer.writerow(task)
        print('Tasks saved successfully to', TASK_FILE)
    except OSError:
        print('Error: Could not save tasks to CSV file.')

def convert_csv_row(row):
    return {
        'name': row['name'],
        'subject': row['subject'],
        'day': int(row['day']),
        'hours': int(row['hours']),
        'importance': int(row['importance']),
        'completed': row['completed'].strip().lower() == 'true'
    }

def load_tasks(silent=False):
    tasks = []
    if not os.path.exists(TASK_FILE):
        if not silent:
            print('No saved CSV file found yet.')
        return tasks
    try:
        with open(TASK_FILE, 'r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    task = convert_csv_row(row)
                    if 0 <= task['day'] <= 6 and 1 <= task['hours'] <= 15 and 1 <= task['importance'] <= 5:
                        tasks.append(task)
                except (ValueError, KeyError):
                    if not silent:
                        print('Warning: Skipped a damaged row in CSV.')
        if not silent:
            print('Loaded', len(tasks), 'tasks from', TASK_FILE)
    except OSError:
        if not silent:
            print('Error: Could not read the CSV file.')
    return tasks

def generate_report(tasks):
    try:
        with open(REPORT_FILE, 'w', encoding='utf-8') as file:
            file.write('=' * 58 + '\n')
            file.write('               DEADLINE CRUNCH PLANNER\n')
            file.write('                WEEKLY SUMMARY REPORT\n')
            file.write('=' * 58 + '\n')
            file.write('Generated on: ' + datetime.now().strftime('%d-%m-%Y %H:%M') + '\n\n')

            file.write('1. WEEKLY OVERVIEW\n' + '-' * 58 + '\n')
            total = len(tasks)
            completed = count_completed(tasks)
            pending = count_pending(tasks)
            hours = total_pending_hours(tasks)
            rate = round((completed / total) * 100, 1) if total > 0 else 0.0
            file.write('Total Tasks     : ' + str(total) + '\n')
            file.write('Completed Tasks : ' + str(completed) + '\n')
            file.write('Pending Tasks   : ' + str(pending) + '\n')
            file.write('Pending Hours   : ' + str(hours) + ' hrs\n')
            file.write('Completion Rate : ' + str(rate) + '%\n\n')

            file.write('2. OVERLOAD DETECTION\n' + '-' * 58 + '\n')
            overloaded = get_overloaded_days(tasks)
            if len(overloaded) == 0:
                file.write('No overloaded days detected.\n\n')
            else:
                for day in overloaded:
                    cnt, hrs = calculate_day_load(tasks, day)
                    file.write(DAYS[day] + ': ' + str(cnt) + ' tasks, ' + str(hrs) + ' hrs [OVERLOADED]\n')
                file.write('\n')

            file.write('3. RECOMMENDED WORK ORDER\n' + '-' * 58 + '\n')
            ranked = get_ranked_tasks(tasks)
            if len(ranked) == 0:
                file.write('All tasks completed.\n\n')
            else:
                idx = 0
                while idx < len(ranked):
                    t = ranked[idx]
                    file.write(str(idx + 1) + '. ' + t['name'] + ' (' + t['subject'] + ') - Due: '
                               + DAY_SHORT[t['day']] + ', Score: ' + str(t['score']) + '\n')
                    idx = idx + 1
                file.write('\n')

            file.write('4. ALL RECORDED TASKS\n' + '-' * 58 + '\n')
            if len(tasks) == 0:
                file.write('No tasks recorded.\n')
            else:
                idx = 0
                while idx < len(tasks):
                    t = tasks[idx]
                    file.write(str(idx + 1) + '. ' + t['name'] + ' | ' + t['subject'] + ' | '
                               + DAY_SHORT[t['day']] + ' | ' + str(t['hours']) + 'h | Imp: '
                               + str(t['importance']) + '/5 | ' + format_status(t) + '\n')
                    idx = idx + 1
        print('Weekly report generated successfully:', REPORT_FILE)
    except OSError:
        print('Error: Could not write the weekly report.')

def load_sample_demo_tasks(tasks):
    sample_list = [
        create_task('DSA Lab Assignment', 'Computer Science', 2, 4, 5, False),
        create_task('Calculus Problem Set', 'Mathematics', 2, 3, 4, False),
        create_task('Physics Lab Record', 'Physics', 2, 3, 3, False),
        create_task('Python Mini Project', 'Computer Science', 4, 5, 5, False),
        create_task('English Communication Essay', 'English', 1, 2, 2, True)
    ]
    for item in sample_list:
        tasks.append(item)
    print('Added', len(sample_list), 'sample tasks for testing!')


# --- MAIN CONTROLLER ---

def handle_menu_choice(choice, tasks):
    if choice == 1:
        add_task(tasks)
    elif choice == 2:
        view_all_tasks(tasks)
    elif choice == 3:
        view_tasks_by_day(tasks)
    elif choice == 4:
        show_tasks_with_status(tasks, False)
    elif choice == 5:
        show_tasks_with_status(tasks, True)
    elif choice == 6:
        update_task(tasks)
    elif choice == 7:
        delete_task(tasks)
    elif choice == 8:
        mark_task_completed(tasks)
    elif choice == 9:
        detect_overloads(tasks)
    elif choice == 10:
        suggest_overload_reschedule(tasks)
    elif choice == 11:
        view_priority_ranking(tasks)
    elif choice == 12:
        recommend_work_order(tasks)
    elif choice == 13:
        view_subject_workload(tasks)
    elif choice == 14:
        weekly_summary(tasks)
    elif choice == 15:
        search_tasks(tasks)
    elif choice == 16:
        save_tasks(tasks)
    elif choice == 17:
        if len(tasks) > 0:
            if not get_yes_no('Overwrite current unsaved list from CSV? (yes/no): '):
                print('Load cancelled.')
                return
        loaded = load_tasks(silent=False)
        tasks.clear()
        tasks.extend(loaded)
    elif choice == 18:
        generate_report(tasks)
    elif choice == 19:
        load_sample_demo_tasks(tasks)

def main():
    tasks = load_tasks(silent=True)
    show_welcome()
    running = True
    while running:
        show_menu()
        choice = get_integer('Enter your choice (0-19): ', 0, 19)
        if choice == 0:
            save_tasks(tasks)
            print('\nThank you for using Deadline Crunch Planner!')
            print('All tasks have been saved to', TASK_FILE + '. Goodbye!')
            running = False
        else:
            handle_menu_choice(choice, tasks)
            pause()

if __name__ == '__main__':
    main()
