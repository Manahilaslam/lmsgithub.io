import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
from datetime import datetime
import webbrowser
import json
import os
import random


class SimpleLMS:
    def __init__(self):
        self.current_user = None
        self.current_role = None
        self.user_data = None

        # Load data from JSON files
        self.load_data()

        # GUI setup
        self.root = tk.Tk()
        self.root.title("🎓 AI-Powered Learning Management System")
        self.root.geometry("1400x800")
        self.root.configure(bg='#f0f2f5')

        # Center window
        self.center_window()

        # Show login screen
        self.show_login()

    def center_window(self):
        """Center window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def load_data(self):
        """Load data from JSON files"""
        # Create data directory if not exists
        if not os.path.exists('data'):
            os.makedirs('data')

        # Users file
        users_file = 'data/users.json'
        if os.path.exists(users_file):
            with open(users_file, 'r') as f:
                self.users = json.load(f)
        else:
            self.users = {
                "admin": {
                    "password": "admin123",
                    "role": "admin",
                    "email": "admin@lms.com",
                    "full_name": "Admin User",
                    "created_date": "2024-01-01"
                },
                "instructor1": {
                    "password": "inst123",
                    "role": "instructor",
                    "email": "john.instructor@lms.com",
                    "full_name": "John Instructor",
                    "expertise": ["AI", "Python", "Data Science"],
                    "courses": [1, 2, 3],
                    "created_date": "2024-01-01"
                },
                "student1": {
                    "password": "stu123",
                    "role": "student",
                    "email": "alice.student@lms.com",
                    "full_name": "Alice Student",
                    "interest": "AI,Programming",
                    "enrolled": [1],
                    "progress": {1: 25},
                    "completed": [],
                    "certificates": [],
                    "created_date": "2024-01-01"
                }
            }
            self.save_users()

        # Courses file
        courses_file = 'data/courses.json'
        if os.path.exists(courses_file):
            with open(courses_file, 'r') as f:
                self.courses = json.load(f)
        else:
            self.courses = {
                1: {
                    "title": "Complete Python Bootcamp",
                    "category": "Programming",
                    "instructor": "instructor1",
                    "description": "Master Python programming from basics to advanced",
                    "duration": "12 weeks",
                    "level": "Beginner",
                    "price": 0,
                    "status": "approved",
                    "modules": [
                        {
                            "title": "Introduction to Python",
                            "content": [
                                {"type": "video", "title": "Welcome to Python",
                                 "url": "https://www.youtube.com/watch?v=kqtD5dpn9C8", "duration": "15 min"},
                                {"type": "notes", "title": "Course Syllabus",
                                 "url": "https://drive.google.com/file/d/1/view?usp=sharing"},
                                {"type": "video", "title": "Installing Python",
                                 "url": "https://www.youtube.com/watch?v=YYXdXT2l-gI", "duration": "10 min"}
                            ]
                        },
                        {
                            "title": "Python Basics",
                            "content": [
                                {"type": "video", "title": "Python Variables",
                                 "url": "https://www.youtube.com/watch?v=khKv-8q7YmY", "duration": "20 min"},
                                {"type": "notes", "title": "Python Cheatsheet",
                                 "url": "https://drive.google.com/file/d/2/view?usp=sharing"},
                                {"type": "video", "title": "Control Structures",
                                 "url": "https://www.youtube.com/watch?v=ZDa-Z5JzLYM", "duration": "25 min"}
                            ]
                        }
                    ],
                    "students_enrolled": 150,
                    "rating": 4.8
                },
                2: {
                    "title": "Machine Learning A-Z",
                    "category": "AI",
                    "instructor": "instructor1",
                    "description": "Learn Machine Learning with Python and TensorFlow",
                    "duration": "16 weeks",
                    "level": "Intermediate",
                    "price": 49.99,
                    "status": "approved",
                    "modules": [
                        {
                            "title": "Introduction to ML",
                            "content": [
                                {"type": "video", "title": "What is Machine Learning?",
                                 "url": "https://www.youtube.com/watch?v=ukzFI9rgwfU", "duration": "18 min"},
                                {"type": "notes", "title": "ML Basics",
                                 "url": "https://drive.google.com/file/d/3/view?usp=sharing"}
                            ]
                        }
                    ],
                    "students_enrolled": 89,
                    "rating": 4.9
                },
                3: {
                    "title": "Web Development 2024",
                    "category": "Web Development",
                    "instructor": "instructor1",
                    "description": "Build modern websites with HTML, CSS, JavaScript",
                    "duration": "10 weeks",
                    "level": "Beginner",
                    "price": 0,
                    "status": "approved",
                    "modules": [
                        {
                            "title": "HTML Fundamentals",
                            "content": [
                                {"type": "video", "title": "HTML Basics",
                                 "url": "https://www.youtube.com/watch?v=UB1O30fR-EE", "duration": "30 min"},
                                {"type": "notes", "title": "HTML Guide",
                                 "url": "https://drive.google.com/file/d/4/view?usp=sharing"}
                            ]
                        }
                    ],
                    "students_enrolled": 200,
                    "rating": 4.6
                }
            }
            self.save_courses()

    def save_users(self):
        """Save users to JSON file"""
        with open('data/users.json', 'w') as f:
            json.dump(self.users, f, indent=4)

    def save_courses(self):
        """Save courses to JSON file"""
        with open('data/courses.json', 'w') as f:
            json.dump(self.courses, f, indent=4)

    # ================== LOGIN ==================
    def show_login(self):
        """Show login screen"""
        self.clear_window()

        # Main container
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True)

        # Left side - Branding
        left_frame = tk.Frame(main_frame, bg='#16213e', width=500)
        left_frame.pack(side='left', fill='both', expand=True)
        left_frame.pack_propagate(False)

        tk.Label(left_frame, text="🎓", font=('Arial', 72),
                 bg='#16213e', fg='#00adb5').pack(pady=80)
        tk.Label(left_frame, text="AI-Powered LMS",
                 font=('Arial', 28, 'bold'), bg='#16213e', fg='white').pack()
        tk.Label(left_frame, text="Smart Learning Management System",
                 font=('Arial', 14), bg='#16213e', fg='#eeeeee').pack(pady=10)

        # Right side - Login Form
        right_frame = tk.Frame(main_frame, bg='white', width=400)
        right_frame.pack(side='right', fill='both', expand=True)
        right_frame.pack_propagate(False)

        form_frame = tk.Frame(right_frame, bg='white')
        form_frame.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(form_frame, text="Welcome Back!",
                 font=('Arial', 24, 'bold'), bg='white', fg='#1a1a2e').pack(pady=(0, 30))

        # Username
        tk.Label(form_frame, text="Username",
                 font=('Arial', 11), bg='white', fg='#666666').pack(anchor='w', pady=(10, 5))
        self.login_user = tk.Entry(form_frame, font=('Arial', 12),
                                   width=30, relief='flat', bg='#f5f5f5')
        self.login_user.pack(pady=(0, 15))
        self.login_user.insert(0, "student1")

        # Password
        tk.Label(form_frame, text="Password",
                 font=('Arial', 11), bg='white', fg='#666666').pack(anchor='w', pady=(5, 5))
        self.login_pass = tk.Entry(form_frame, font=('Arial', 12),
                                   width=30, show="•", relief='flat', bg='#f5f5f5')
        self.login_pass.pack(pady=(0, 30))
        self.login_pass.insert(0, "stu123")

        # Login Button
        login_btn = tk.Button(form_frame, text="Login",
                              font=('Arial', 12, 'bold'), bg='#00adb5', fg='white',
                              width=20, height=2, cursor='hand2', relief='flat',
                              command=self.perform_login)
        login_btn.pack(pady=(0, 20))

        # Register link
        tk.Label(form_frame, text="Don't have an account?",
                 font=('Arial', 10), bg='white', fg='#666666').pack()
        tk.Button(form_frame, text="Create Account",
                  font=('Arial', 10, 'underline'), bg='white', fg='#00adb5',
                  borderwidth=0, cursor='hand2',
                  command=self.show_register).pack()

        # Test credentials
        cred_frame = tk.Frame(form_frame, bg='white')
        cred_frame.pack(pady=30)

        tk.Label(cred_frame, text="Test Credentials:",
                 font=('Arial', 9, 'bold'), bg='white', fg='#666666').pack()

        credentials = [
            "Admin: admin / admin123",
            "Instructor: instructor1 / inst123",
            "Student: student1 / stu123"
        ]

        for cred in credentials:
            tk.Label(cred_frame, text=cred,
                     font=('Arial', 8), bg='white', fg='#999999').pack()

    def perform_login(self):
        """Handle login authentication"""
        username = self.login_user.get().strip()
        password = self.login_pass.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return

        if username in self.users and self.users[username]['password'] == password:
            self.current_user = username
            self.current_role = self.users[username]['role']
            self.user_data = self.users[username]

            messagebox.showinfo("Login Successful",
                                f"Welcome, {self.users[username]['full_name']}!")
            self.show_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    def show_register(self):
        """Show registration window"""
        register_window = tk.Toplevel(self.root)
        register_window.title("Create Account")
        register_window.geometry("500x700")
        register_window.configure(bg='white')
        register_window.resizable(False, False)

        register_window.transient(self.root)
        register_window.grab_set()

        tk.Label(register_window, text="Create New Account",
                 font=('Arial', 20, 'bold'), bg='white', fg='#1a1a2e').pack(pady=30)

        form_container = tk.Frame(register_window, bg='white')
        form_container.pack(padx=40, fill='both', expand=True)

        # Form fields
        fields = [
            ("Full Name", "full_name"),
            ("Email Address", "email"),
            ("Username", "username"),
            ("Password", "password"),
            ("Confirm Password", "confirm_password")
        ]

        self.register_entries = {}
        for label, field_name in fields:
            frame = tk.Frame(form_container, bg='white')
            frame.pack(fill='x', pady=8)

            tk.Label(frame, text=label,
                     font=('Arial', 10, 'bold'), bg='white', fg='#444444').pack(anchor='w')

            if 'password' in field_name:
                entry = tk.Entry(frame, font=('Arial', 11), show="•",
                                 relief='flat', bg='#f5f5f5')
            else:
                entry = tk.Entry(frame, font=('Arial', 11),
                                 relief='flat', bg='#f5f5f5')

            entry.pack(fill='x', pady=5, ipady=8)
            self.register_entries[field_name] = entry

        # Role selection
        tk.Label(form_container, text="Account Type",
                 font=('Arial', 10, 'bold'), bg='white', fg='#444444').pack(anchor='w', pady=(15, 5))

        self.register_role = tk.StringVar(value="student")
        role_frame = tk.Frame(form_container, bg='white')
        role_frame.pack(fill='x', pady=5)

        tk.Radiobutton(role_frame, text="Student", variable=self.register_role,
                       value="student", bg='white', font=('Arial', 10)).pack(side='left', padx=20)
        tk.Radiobutton(role_frame, text="Instructor", variable=self.register_role,
                       value="instructor", bg='white', font=('Arial', 10)).pack(side='left', padx=20)

        # Register button
        def register_action():
            username = self.register_entries['username'].get().strip()
            password = self.register_entries['password'].get().strip()
            confirm_password = self.register_entries['confirm_password'].get().strip()
            full_name = self.register_entries['full_name'].get().strip()
            email = self.register_entries['email'].get().strip()

            # Validation
            if not all([username, password, full_name, email]):
                messagebox.showerror("Error", "All fields are required!")
                return

            if password != confirm_password:
                messagebox.showerror("Error", "Passwords do not match!")
                return

            if username in self.users:
                messagebox.showerror("Error", "Username already exists!")
                return

            # Create user
            user_data = {
                "password": password,
                "full_name": full_name,
                "email": email,
                "role": self.register_role.get(),
                "created_date": datetime.now().strftime('%Y-%m-%d')
            }

            if self.register_role.get() == 'student':
                user_data['interest'] = "AI,Programming"
                user_data['enrolled'] = []
                user_data['progress'] = {}
                user_data['completed'] = []
                user_data['certificates'] = []
            elif self.register_role.get() == 'instructor':
                user_data['expertise'] = ["General"]
                user_data['courses'] = []

            self.users[username] = user_data
            self.save_users()

            messagebox.showinfo("Success", "Account created successfully!")
            register_window.destroy()

        tk.Button(form_container, text="Create Account",
                  font=('Arial', 12, 'bold'), bg='#00adb5', fg='white',
                  padx=30, pady=12, cursor='hand2', relief='flat',
                  command=register_action).pack(pady=30)

    def logout(self):
        """Logout user and return to login screen"""
        self.current_user = None
        self.current_role = None
        self.user_data = None
        self.show_login()

    # ================== DASHBOARD ==================
    def show_dashboard(self):
        """Show main dashboard"""
        self.clear_window()

        # Sidebar
        sidebar = tk.Frame(self.root, bg='#2c3e50', width=280)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)

        # User info
        user_frame = tk.Frame(sidebar, bg='#34495e', padx=20, pady=25)
        user_frame.pack(fill='x', pady=(0, 20))

        avatar_text = self.user_data['full_name'][0].upper()
        tk.Label(user_frame, text=avatar_text,
                 font=('Arial', 24, 'bold'), bg='#3498db',
                 fg='white', width=3, height=1).pack(pady=(0, 15))

        tk.Label(user_frame, text=self.user_data['full_name'],
                 font=('Arial', 16, 'bold'), bg='#34495e', fg='white').pack()
        tk.Label(user_frame, text=self.user_data['email'],
                 font=('Arial', 11), bg='#34495e', fg='#bdc3c7').pack(pady=(5, 0))
        tk.Label(user_frame, text=f"{self.current_role.upper()}",
                 font=('Arial', 10, 'bold'), bg='#34495e', fg='#2ecc71').pack(pady=(10, 0))

        # Navigation menu
        nav_frame = tk.Frame(sidebar, bg='#2c3e50')
        nav_frame.pack(fill='x', padx=10, pady=20)

        if self.current_role == 'student':
            menu_items = [
                ("🏠 Dashboard", self.show_student_dashboard),
                ("📚 Browse Courses", self.show_courses),
                ("🤖 AI Recommendations", self.show_ai_recommendations),
                ("📊 My Progress", self.show_progress),
                ("🏆 My Certificates", self.show_certificates),
                ("📝 Assignments", self.show_assignments)
            ]
        elif self.current_role == 'instructor':
            menu_items = [
                ("🏠 Dashboard", self.show_instructor_dashboard),
                ("📚 My Courses", self.show_instructor_courses),
                ("➕ Create Course", self.create_course),
                ("📊 Analytics", self.show_instructor_analytics)
            ]
        else:  # admin
            menu_items = [
                ("🏠 Dashboard", self.show_admin_dashboard),
                ("👥 User Management", self.manage_users),
                ("📚 Course Approval", self.course_approval),
                ("📊 System Analytics", self.system_analytics)
            ]

        for text, command in menu_items:
            btn = tk.Button(nav_frame, text=text, anchor='w',
                            font=('Arial', 11), bg='#2c3e50', fg='white',
                            padx=20, pady=12, command=command, relief='flat')
            btn.pack(fill='x', pady=2)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg='#34495e'))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg='#2c3e50'))

        # Logout button
        logout_btn = tk.Button(sidebar, text="🚪 Logout", font=('Arial', 11, 'bold'),
                               bg='#e74c3c', fg='white', pady=12,
                               command=self.logout)
        logout_btn.pack(side='bottom', fill='x', padx=10, pady=20)
        logout_btn.bind("<Enter>", lambda e: logout_btn.config(bg='#c0392b'))
        logout_btn.bind("<Leave>", lambda e: logout_btn.config(bg='#e74c3c'))

        # Main content area
        self.main_content = tk.Frame(self.root, bg='#f0f2f5')
        self.main_content.pack(side='right', expand=True, fill='both')

        # Show appropriate dashboard
        if self.current_role == 'student':
            self.show_student_dashboard()
        elif self.current_role == 'instructor':
            self.show_instructor_dashboard()
        else:
            self.show_admin_dashboard()

    # ================== STUDENT FEATURES ==================
    def show_student_dashboard(self):
        """Show student dashboard"""
        self.clear_main_content()

        # Header
        header_frame = tk.Frame(self.main_content, bg='white', pady=30, padx=40)
        header_frame.pack(fill='x')

        tk.Label(header_frame, text=f"Welcome back, {self.user_data['full_name']}!",
                 font=('Arial', 28, 'bold'), bg='white', fg='#2c3e50').pack(anchor='w')
        tk.Label(header_frame, text=datetime.now().strftime("%A, %B %d, %Y"),
                 font=('Arial', 12), bg='white', fg='#7f8c8d').pack(anchor='w', pady=(5, 0))

        # Stats cards
        stats_frame = tk.Frame(self.main_content, bg='#f0f2f5', pady=30, padx=40)
        stats_frame.pack(fill='x')

        enrolled = len(self.user_data.get('enrolled', []))
        completed = len(self.user_data.get('completed', []))
        in_progress = enrolled - completed
        avg_progress = 0

        if enrolled > 0:
            total_progress = sum(self.user_data['progress'].values())
            avg_progress = total_progress // enrolled

        stats = [
            ("Enrolled Courses", enrolled, "#3498db"),
            ("Completed Courses", completed, "#2ecc71"),
            ("In Progress", in_progress, "#f39c12"),
            ("Avg. Progress", f"{avg_progress}%", "#9b59b6")
        ]

        for i, (title, value, color) in enumerate(stats):
            card = tk.Frame(stats_frame, bg=color, padx=20, pady=15)
            card.grid(row=0, column=i, padx=10, sticky='nsew')

            tk.Label(card, text=str(value),
                     font=('Arial', 24, 'bold'), bg=color, fg='white').pack()
            tk.Label(card, text=title,
                     font=('Arial', 11), bg=color, fg='white').pack(pady=(5, 0))

            stats_frame.grid_columnconfigure(i, weight=1)

        # Quick actions
        actions_frame = tk.Frame(self.main_content, bg='white', pady=20, padx=40)
        actions_frame.pack(fill='x')

        tk.Label(actions_frame, text="Quick Actions",
                 font=('Arial', 18, 'bold'), bg='white', fg='#2c3e50').pack(anchor='w')

        action_buttons = [
            ("📚 Browse Courses", "#3498db", self.show_courses),
            ("🤖 AI Recommendations", "#9b59b6", self.show_ai_recommendations),
            ("📊 View Progress", "#2ecc71", self.show_progress),
            ("🏆 My Certificates", "#e67e22", self.show_certificates)
        ]

        btn_container = tk.Frame(actions_frame, bg='white')
        btn_container.pack(pady=15)

        for text, color, command in action_buttons:
            btn = tk.Button(btn_container, text=text,
                            font=('Arial', 11), bg=color, fg='white',
                            padx=20, pady=12, command=command)
            btn.pack(side='left', padx=5)

    def show_courses(self):
        """Show all available courses"""
        self.clear_main_content()

        tk.Label(self.main_content, text="Available Courses",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # Courses container
        courses_frame = tk.Frame(self.main_content, bg='#f0f2f5', padx=40)
        courses_frame.pack(fill='both', expand=True)

        # Get approved courses
        approved_courses = [course for course in self.courses.values()
                            if course['status'] == 'approved']

        for course in approved_courses:
            # Find course ID
            course_id = None
            for cid, c in self.courses.items():
                if c == course:
                    course_id = cid
                    break

            if course_id:
                self.create_course_card(courses_frame, course_id, course)

    def create_course_card(self, parent, course_id, course):
        """Create a course card"""
        card = tk.Frame(parent, bg='white', padx=20, pady=15)
        card.pack(fill='x', pady=10)

        # Course header
        header_frame = tk.Frame(card, bg='white')
        header_frame.pack(fill='x', pady=(0, 10))

        tk.Label(header_frame, text=course['title'],
                 font=('Arial', 16, 'bold'), bg='white', fg='#2c3e50').pack(side='left')

        # Price tag
        price = course.get('price', 0)
        if price == 0:
            price_label = tk.Label(header_frame, text="FREE",
                                   font=('Arial', 12, 'bold'), bg='#2ecc71',
                                   fg='white', padx=10, pady=2)
        else:
            price_label = tk.Label(header_frame, text=f"${price}",
                                   font=('Arial', 12, 'bold'), bg='#e74c3c',
                                   fg='white', padx=10, pady=2)
        price_label.pack(side='right')

        # Course info
        info_text = f"{course['category']} • {course['level']} • {course['duration']}"
        tk.Label(card, text=info_text, font=('Arial', 11),
                 bg='white', fg='#7f8c8d').pack(anchor='w', pady=(0, 10))

        # Description
        tk.Label(card, text=course['description'], font=('Arial', 11),
                 bg='white', fg='#34495e', wraplength=800, justify='left').pack(anchor='w', pady=(0, 15))

        # Rating
        rating_frame = tk.Frame(card, bg='white')
        rating_frame.pack(anchor='w', pady=(0, 15))

        tk.Label(rating_frame, text="⭐", bg='white').pack(side='left')
        tk.Label(rating_frame, text=f"{course['rating']}/5",
                 font=('Arial', 11), bg='white', fg='#f39c12').pack(side='left', padx=(2, 10))
        tk.Label(rating_frame, text=f"({course['students_enrolled']} students)",
                 font=('Arial', 11), bg='white', fg='#7f8c8d').pack(side='left')

        # Action buttons
        action_frame = tk.Frame(card, bg='white')
        action_frame.pack(fill='x')

        enrolled_courses = self.user_data.get('enrolled', [])

        if course_id in enrolled_courses:
            progress = self.user_data['progress'].get(course_id, 0)
            if course_id in self.user_data.get('completed', []):
                tk.Button(action_frame, text="🏆 View Certificate",
                          bg='#9b59b6', fg='white', padx=20,
                          command=lambda cid=course_id: self.view_certificate(cid)).pack(side='right')
            else:
                tk.Button(action_frame, text=f"Continue ({progress}%)",
                          bg='#3498db', fg='white', padx=20,
                          command=lambda cid=course_id: self.open_course(cid)).pack(side='right')
        else:
            tk.Button(action_frame, text="Enroll Now",
                      bg='#2ecc71', fg='white', padx=20,
                      command=lambda cid=course_id: self.enroll_course(cid)).pack(side='right')

    def enroll_course(self, course_id):
        """Enroll student in a course"""
        if course_id not in self.user_data['enrolled']:
            self.user_data['enrolled'].append(course_id)
            self.user_data['progress'][course_id] = 0
            self.save_users()
            messagebox.showinfo("Success", "Successfully enrolled in the course!")
            self.show_courses()

    def open_course(self, course_id):
        """Open course content"""
        self.clear_main_content()

        course = self.courses[course_id]
        progress = self.user_data['progress'].get(course_id, 0)

        # Header
        header_frame = tk.Frame(self.main_content, bg='#3498db', pady=30, padx=40)
        header_frame.pack(fill='x')

        tk.Label(header_frame, text=course['title'],
                 font=('Arial', 24, 'bold'), bg='#3498db', fg='white').pack(anchor='w')

        # Progress section
        progress_frame = tk.Frame(self.main_content, bg='white', pady=20, padx=40)
        progress_frame.pack(fill='x')

        tk.Label(progress_frame, text=f"Your Progress: {progress}%",
                 font=('Arial', 14), bg='white').pack(anchor='w')

        # Progress bar
        prog_bar = ttk.Progressbar(progress_frame, length=400, mode='determinate')
        prog_bar.pack(anchor='w', pady=10)
        prog_bar['value'] = progress

        # Course content
        content_frame = tk.Frame(self.main_content, bg='white', pady=20, padx=40)
        content_frame.pack(fill='both', expand=True)

        modules = course.get('modules', [])
        for i, module in enumerate(modules, 1):
            module_frame = tk.Frame(content_frame, bg='#ecf0f1', pady=15, padx=20)
            module_frame.pack(fill='x', pady=10)

            tk.Label(module_frame, text=f"Module {i}: {module['title']}",
                     font=('Arial', 14, 'bold'), bg='#ecf0f1').pack(anchor='w')

            for content_item in module.get('content', []):
                content_frame_item = tk.Frame(module_frame, bg='white', pady=8, padx=10)
                content_frame_item.pack(fill='x', pady=2)

                icon = "▶️" if content_item['type'] == 'video' else "📄"
                duration = f" ({content_item['duration']})" if 'duration' in content_item else ""
                tk.Label(content_frame_item, text=f"{icon} {content_item['title']}{duration}",
                         font=('Arial', 11), bg='white').pack(side='left')

                tk.Button(content_frame_item, text="View", bg='#3498db', fg='white',
                          padx=15, command=lambda url=content_item['url']: self.open_content(url)).pack(side='right')

        # Action buttons
        action_frame = tk.Frame(self.main_content, bg='white', pady=20, padx=40)
        action_frame.pack(fill='x')

        if progress < 100:
            tk.Button(action_frame, text="Mark Module Complete",
                      bg='#2ecc71', fg='white', font=('Arial', 12),
                      padx=30, pady=10,
                      command=lambda: self.update_progress(course_id)).pack(side='left')

        tk.Button(action_frame, text="Back to Courses",
                  bg='#95a5a6', fg='white', font=('Arial', 12),
                  padx=30, pady=10,
                  command=self.show_courses).pack(side='right')

    def open_content(self, url):
        """Open content in browser"""
        webbrowser.open(url)
        messagebox.showinfo("Opening", "Opening content in your browser...")

    def update_progress(self, course_id):
        """Update course progress"""
        current_progress = self.user_data['progress'].get(course_id, 0)
        new_progress = min(100, current_progress + 25)

        self.user_data['progress'][course_id] = new_progress

        if new_progress == 100:
            # Mark course as completed
            if course_id not in self.user_data['completed']:
                self.user_data['completed'].append(course_id)
                self.generate_certificate(course_id)
                messagebox.showinfo("Congratulations!",
                                    f"Course completed! Certificate has been generated.")

        self.save_users()
        self.open_course(course_id)

    def show_ai_recommendations(self):
        """Show AI recommendations"""
        self.clear_main_content()

        tk.Label(self.main_content, text="🤖 AI Course Recommendations",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # AI analysis
        analysis_frame = tk.Frame(self.main_content, bg='#e8f4f8', pady=20, padx=40)
        analysis_frame.pack(fill='x', pady=20)

        enrolled_courses = set(self.user_data.get('enrolled', []))
        completed_courses = set(self.user_data.get('completed', []))

        if enrolled_courses:
            completion_rate = (len(completed_courses) / len(enrolled_courses)) * 100
            if completion_rate < 30:
                learning_style = "Beginner"
                suggestion = "Focus on completing one course at a time"
            elif completion_rate < 70:
                learning_style = "Intermediate"
                suggestion = "Great progress! Consider joining study groups"
            else:
                learning_style = "Advanced"
                suggestion = "Excellent! Try more challenging courses"
        else:
            learning_style = "New Learner"
            suggestion = "Start with beginner courses in your interest area"
            completion_rate = 0

        analysis_text = f"""
        📊 AI Analysis:
        • Learning Style: {learning_style}
        • Courses Enrolled: {len(enrolled_courses)}
        • Courses Completed: {len(completed_courses)}
        • Completion Rate: {completion_rate:.1f}%

        💡 Recommendation: {suggestion}
        """

        tk.Label(analysis_frame, text=analysis_text.strip(),
                 font=('Arial', 11), bg='#e8f4f8', fg='#2c3e50',
                 justify='left').pack(anchor='w')

        # Recommendations
        rec_frame = tk.Frame(self.main_content, bg='#f0f2f5', padx=40)
        rec_frame.pack(fill='both', expand=True)

        tk.Label(rec_frame, text="Recommended For You",
                 font=('Arial', 18, 'bold'), bg='#f0f2f5', fg='#2c3e50').pack(anchor='w', pady=(0, 20))

        # Find recommendations
        recommendations = []
        for course_id, course in self.courses.items():
            if (course['status'] == 'approved' and
                    course_id not in enrolled_courses and
                    course_id not in completed_courses):
                # Calculate AI score
                score = random.randint(70, 95)
                reasons = ["Matches popular courses", "High student rating", "Beginner friendly"]

                recommendations.append({
                    'course_id': course_id,
                    'course': course,
                    'score': score,
                    'reasons': random.sample(reasons, 2)
                })

        # Sort by score
        recommendations.sort(key=lambda x: x['score'], reverse=True)

        if not recommendations:
            tk.Label(rec_frame, text="Complete your current courses to get more recommendations!",
                     font=('Arial', 14), bg='#f0f2f5', fg='#7f8c8d').pack(pady=50)
            return

        # Show top recommendations
        for rec in recommendations[:3]:
            course = rec['course']
            card = tk.Frame(rec_frame, bg='white', pady=15, padx=20)
            card.pack(fill='x', pady=10)

            # AI badge
            tk.Label(card, text="🤖 AI RECOMMENDED",
                     font=('Arial', 9, 'bold'), bg='#9b59b6',
                     fg='white', padx=10, pady=2).pack(anchor='w')

            tk.Label(card, text=course['title'],
                     font=('Arial', 16, 'bold'), bg='white', fg='#2c3e50').pack(anchor='w', pady=(10, 5))

            # Score
            tk.Label(card, text=f"Match Score: {rec['score']}%",
                     font=('Arial', 12), bg='white', fg='#27ae60').pack(anchor='w', pady=(0, 10))

            # Reasons
            for reason in rec['reasons']:
                tk.Label(card, text=f"✓ {reason}",
                         font=('Arial', 10), bg='white', fg='#7f8c8d').pack(anchor='w', padx=10)

            # Enroll button
            tk.Button(card, text="Enroll Now", bg='#3498db', fg='white',
                      padx=20, pady=8,
                      command=lambda cid=rec['course_id']: self.enroll_course(cid)).pack(anchor='e', pady=10)

    def show_progress(self):
        """Show student progress"""
        self.clear_main_content()

        tk.Label(self.main_content, text="📊 My Learning Progress",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        enrolled_courses = self.user_data.get('enrolled', [])

        if not enrolled_courses:
            tk.Label(self.main_content, text="You haven't enrolled in any courses yet.",
                     font=('Arial', 14), bg='#f0f2f5', fg='#7f8c8d').pack(pady=100)
            return

        # Progress summary
        summary_frame = tk.Frame(self.main_content, bg='white', pady=20, padx=40)
        summary_frame.pack(fill='x')

        completed = len(self.user_data.get('completed', []))
        in_progress = len(enrolled_courses) - completed

        tk.Label(summary_frame, text=f"Total Courses: {len(enrolled_courses)}",
                 font=('Arial', 14), bg='white').pack(side='left', padx=20)
        tk.Label(summary_frame, text=f"Completed: {completed}",
                 font=('Arial', 14), bg='white', fg='#2ecc71').pack(side='left', padx=20)
        tk.Label(summary_frame, text=f"In Progress: {in_progress}",
                 font=('Arial', 14), bg='white', fg='#f39c12').pack(side='left', padx=20)

        # Course progress details
        details_frame = tk.Frame(self.main_content, bg='#f0f2f5', padx=40)
        details_frame.pack(fill='both', expand=True)

        for course_id in enrolled_courses:
            if course_id in self.courses:
                course = self.courses[course_id]
                progress = self.user_data['progress'].get(course_id, 0)

                course_frame = tk.Frame(details_frame, bg='white', pady=15, padx=20)
                course_frame.pack(fill='x', pady=10)

                # Course title and progress
                title_frame = tk.Frame(course_frame, bg='white')
                title_frame.pack(fill='x', pady=(0, 10))

                tk.Label(title_frame, text=course['title'],
                         font=('Arial', 14, 'bold'), bg='white').pack(side='left')

                status_text = "✅ Completed" if course_id in self.user_data.get('completed', []) else f"🔄 {progress}%"
                tk.Label(title_frame, text=status_text,
                         font=('Arial', 12), bg='white',
                         fg='#2ecc71' if progress == 100 else '#3498db').pack(side='right')

                # Progress bar
                bar_frame = tk.Frame(course_frame, bg='#ecf0f1', height=10)
                bar_frame.pack(fill='x')

                progress_width = progress * 3
                tk.Frame(bar_frame, bg='#2ecc71', width=progress_width).pack(side='left', fill='y')

    def show_certificates(self):
        """Show student certificates"""
        self.clear_main_content()

        tk.Label(self.main_content, text="🏆 My Certificates",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        completed_courses = self.user_data.get('completed', [])

        if not completed_courses:
            tk.Label(self.main_content, text="No certificates yet. Complete courses to earn certificates!",
                     font=('Arial', 14), bg='#f0f2f5', fg='#7f8c8d').pack(pady=100)
            return

        # Certificates grid
        grid_frame = tk.Frame(self.main_content, bg='#f0f2f5', padx=40, pady=20)
        grid_frame.pack(fill='both', expand=True)

        # Create 2 columns
        for i, course_id in enumerate(completed_courses):
            if course_id in self.courses:
                course = self.courses[course_id]
                row = i // 2
                col = i % 2

                if not hasattr(grid_frame, 'grid_frames'):
                    grid_frame.grid_frames = {}

                if row not in grid_frame.grid_frames:
                    grid_frame.grid_frames[row] = tk.Frame(grid_frame, bg='#f0f2f5')
                    grid_frame.grid_frames[row].pack(fill='x', pady=10)

                # Create certificate card
                card = tk.Frame(grid_frame.grid_frames[row], bg='#fff9e6',
                                relief='solid', borderwidth=2, padx=25, pady=25)
                card.pack(side='left', fill='both', expand=True, padx=10)

                # Certificate design
                tk.Label(card, text="CERTIFICATE OF COMPLETION",
                         font=('Arial', 18, 'bold'), bg='#fff9e6', fg='#d35400').pack(pady=10)

                tk.Label(card, text="This is to certify that",
                         font=('Arial', 12), bg='#fff9e6').pack()

                tk.Label(card, text=self.user_data['full_name'],
                         font=('Arial', 20, 'bold'), bg='#fff9e6', fg='#2c3e50').pack(pady=10)

                tk.Label(card, text="has successfully completed the course",
                         font=('Arial', 12), bg='#fff9e6').pack()

                tk.Label(card, text=course['title'],
                         font=('Arial', 16, 'bold'), bg='#fff9e6', fg='#27ae60').pack(pady=10)

                tk.Label(card, text=f"Completed on: {datetime.now().strftime('%B %d, %Y')}",
                         font=('Arial', 10), bg='#fff9e6').pack(pady=20)

                tk.Label(card, text=f"Certificate ID: CERT-{course_id:03d}-{self.current_user.upper()}",
                         font=('Arial', 9), bg='#fff9e6', fg='#7f8c8d').pack()

                # Download button
                tk.Button(card, text="📥 Download PDF", bg='#2ecc71', fg='white',
                          padx=20, pady=8,
                          command=lambda cid=course_id: self.download_certificate(cid)).pack(pady=10)

    def generate_certificate(self, course_id):
        """Generate certificate for completed course"""
        if course_id not in self.courses:
            return None

        course = self.courses[course_id]

        # Create certificate
        certificate = {
            'certificate_id': f"CERT-{course_id:03d}-{self.current_user.upper()}",
            'student_name': self.user_data['full_name'],
            'course_title': course['title'],
            'issue_date': datetime.now().strftime('%Y-%m-%d'),
            'completion_date': datetime.now().strftime('%B %d, %Y')
        }

        # Add certificate to user's record
        if 'certificates' not in self.user_data:
            self.user_data['certificates'] = []
        self.user_data['certificates'].append(certificate)

        self.save_users()
        return certificate

    def view_certificate(self, course_id):
        """View certificate details"""
        certificate = self.generate_certificate(course_id)
        if certificate:
            messagebox.showinfo("Certificate Details",
                                f"Certificate ID: {certificate['certificate_id']}\n\n"
                                f"Student: {certificate['student_name']}\n"
                                f"Course: {certificate['course_title']}\n"
                                f"Completed: {certificate['completion_date']}\n\n"
                                f"Certificate is ready for download!")

    def download_certificate(self, course_id):
        """Download certificate"""
        course = self.courses[course_id]

        messagebox.showinfo("Download Certificate",
                            f"Downloading certificate for: {course['title']}\n\n"
                            f"Student: {self.user_data['full_name']}\n"
                            f"Certificate ID: CERT-{course_id:03d}-{self.current_user.upper()}\n\n"
                            f"Certificate download has started...")

    # ================== INSTRUCTOR FEATURES ==================
    def show_instructor_dashboard(self):
        """Show instructor dashboard"""
        self.clear_main_content()

        # Header
        header_frame = tk.Frame(self.main_content, bg='white', pady=30, padx=40)
        header_frame.pack(fill='x')

        tk.Label(header_frame, text=f"Instructor Dashboard",
                 font=('Arial', 28, 'bold'), bg='white', fg='#2c3e50').pack(anchor='w')

        # Stats cards
        stats_frame = tk.Frame(self.main_content, bg='#f0f2f5', pady=30, padx=40)
        stats_frame.pack(fill='x')

        # Get instructor courses
        instructor_courses = [c for c in self.courses.values()
                              if c.get('instructor') == self.current_user]

        total_students = sum(c.get('students_enrolled', 0) for c in instructor_courses)
        total_courses = len(instructor_courses)
        avg_rating = sum(c.get('rating', 0) for c in instructor_courses) / max(total_courses, 1)

        stats = [
            ("My Courses", total_courses, "#3498db"),
            ("Total Students", total_students, "#2ecc71"),
            ("Avg. Rating", f"{avg_rating:.1f}/5", "#f39c12"),
            ("Revenue", f"${total_students * 29.99:.2f}", "#9b59b6")
        ]

        for i, (title, value, color) in enumerate(stats):
            card = tk.Frame(stats_frame, bg=color, padx=20, pady=15)
            card.grid(row=0, column=i, padx=10, sticky='nsew')

            tk.Label(card, text=str(value),
                     font=('Arial', 24, 'bold'), bg=color, fg='white').pack()
            tk.Label(card, text=title,
                     font=('Arial', 11), bg=color, fg='white').pack(pady=(5, 0))

            stats_frame.grid_columnconfigure(i, weight=1)

    def show_instructor_courses(self):
        """Show instructor's courses"""
        self.clear_main_content()

        tk.Label(self.main_content, text="My Courses",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # Courses container
        courses_frame = tk.Frame(self.main_content, bg='#f0f2f5', padx=40)
        courses_frame.pack(fill='both', expand=True)

        # Get instructor's courses
        instructor_courses = [course for course in self.courses.values()
                              if course.get('instructor') == self.current_user]

        for course in instructor_courses:
            card = tk.Frame(courses_frame, bg='white', padx=20, pady=15)
            card.pack(fill='x', pady=10)

            tk.Label(card, text=course['title'],
                     font=('Arial', 16, 'bold'), bg='white').pack(anchor='w')

            status = course.get('status', 'pending')
            status_color = '#2ecc71' if status == 'approved' else '#f39c12'
            tk.Label(card, text=status.upper(),
                     font=('Arial', 10, 'bold'), bg=status_color,
                     fg='white', padx=10, pady=2).pack(anchor='e')

    def create_course(self):
        """Create new course"""
        self.clear_main_content()

        tk.Label(self.main_content, text="Create New Course",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # Simple form
        form_frame = tk.Frame(self.main_content, bg='white', padx=40, pady=20)
        form_frame.pack(fill='both', expand=True)

        tk.Label(form_frame, text="Course Title", bg='white').pack(anchor='w')
        title_entry = tk.Entry(form_frame, width=50)
        title_entry.pack(fill='x', pady=(0, 10))

        tk.Label(form_frame, text="Description", bg='white').pack(anchor='w')
        desc_text = scrolledtext.ScrolledText(form_frame, height=4)
        desc_text.pack(fill='x', pady=(0, 10))

        def submit_course():
            course_data = {
                'title': title_entry.get(),
                'description': desc_text.get("1.0", tk.END).strip(),
                'category': 'Programming',
                'duration': '10 weeks',
                'level': 'Beginner',
                'price': 0,
                'instructor': self.current_user,
                'status': 'pending',
                'modules': [],
                'students_enrolled': 0,
                'rating': 0.0
            }

            # Generate course ID
            course_id = max(self.courses.keys()) + 1 if self.courses else 1
            self.courses[course_id] = course_data
            self.save_courses()

            messagebox.showinfo("Success", "Course submitted for approval!")
            self.show_instructor_courses()

        tk.Button(form_frame, text="Submit Course",
                  bg='#2ecc71', fg='white', padx=30, pady=10,
                  command=submit_course).pack(pady=20)

    def show_instructor_analytics(self):
        """Show instructor analytics"""
        self.clear_main_content()

        tk.Label(self.main_content, text="Instructor Analytics",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        content_frame = tk.Frame(self.main_content, bg='white', padx=40, pady=20)
        content_frame.pack(fill='both', expand=True)

        tk.Label(content_frame, text="Analytics dashboard will show course performance metrics.",
                 font=('Arial', 14), bg='white', fg='#7f8c8d').pack(pady=50)

    # ================== ADMIN FEATURES ==================
    def show_admin_dashboard(self):
        """Show admin dashboard"""
        self.clear_main_content()

        # Header
        header_frame = tk.Frame(self.main_content, bg='white', pady=30, padx=40)
        header_frame.pack(fill='x')

        tk.Label(header_frame, text="Admin Dashboard",
                 font=('Arial', 28, 'bold'), bg='white', fg='#2c3e50').pack(anchor='w')

        # Stats cards
        stats_frame = tk.Frame(self.main_content, bg='#f0f2f5', pady=30, padx=40)
        stats_frame.pack(fill='x')

        total_users = len(self.users)
        total_courses = len(self.courses)
        active_courses = len([c for c in self.courses.values() if c['status'] == 'approved'])

        stats = [
            ("Total Users", total_users, "#3498db"),
            ("Total Courses", total_courses, "#2ecc71"),
            ("Active Courses", active_courses, "#f39c12"),
            ("Pending Approvals", 0, "#9b59b6")
        ]

        for i, (title, value, color) in enumerate(stats):
            card = tk.Frame(stats_frame, bg=color, padx=20, pady=15)
            card.grid(row=0, column=i, padx=10, sticky='nsew')

            tk.Label(card, text=str(value),
                     font=('Arial', 24, 'bold'), bg=color, fg='white').pack()
            tk.Label(card, text=title,
                     font=('Arial', 11), bg=color, fg='white').pack(pady=(5, 0))

            stats_frame.grid_columnconfigure(i, weight=1)

    def manage_users(self):
        """Show user management"""
        self.clear_main_content()

        tk.Label(self.main_content, text="👥 User Management",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # Users table
        table_frame = tk.Frame(self.main_content, bg='white', padx=40, pady=20)
        table_frame.pack(fill='both', expand=True)

        # Simple table
        for username, user in self.users.items():
            row = tk.Frame(table_frame, bg='white')
            row.pack(fill='x', pady=5)

            tk.Label(row, text=username, width=15, anchor='w', bg='white').pack(side='left')
            tk.Label(row, text=user.get('full_name', ''), width=20, anchor='w', bg='white').pack(side='left')
            tk.Label(row, text=user.get('email', ''), width=30, anchor='w', bg='white').pack(side='left')
            tk.Label(row, text=user.get('role', ''), width=10, anchor='w', bg='white').pack(side='left')

    def course_approval(self):
        """Show course approval"""
        self.clear_main_content()

        tk.Label(self.main_content, text="📚 Course Approval",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # No pending courses in sample data
        tk.Label(self.main_content, text="No courses pending approval",
                 font=('Arial', 14), bg='#f0f2f5', fg='#7f8c8d').pack(pady=100)

    def system_analytics(self):
        """Show system analytics"""
        self.clear_main_content()

        tk.Label(self.main_content, text="📈 System Analytics",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # Analytics content
        content_frame = tk.Frame(self.main_content, bg='white', padx=40, pady=20)
        content_frame.pack(fill='both', expand=True)

        analytics_text = """
        📊 System Overview:

        • Total Users: 3
        • Total Courses: 3
        • Active Courses: 3
        • Total Revenue: $0.00
        • System Uptime: 100%
        • Active Sessions: 1
        """

        tk.Label(content_frame, text=analytics_text.strip(),
                 font=('Arial', 12), bg='white', fg='#2c3e50',
                 justify='left').pack(anchor='w')

    # ================== COMMON FEATURES ==================
    def show_assignments(self):
        """Show assignments"""
        self.clear_main_content()

        tk.Label(self.main_content, text="📝 Assignments",
                 font=('Arial', 24, 'bold'), bg='#f0f2f5').pack(pady=20)

        # Assignments content
        content_frame = tk.Frame(self.main_content, bg='white', padx=40, pady=20)
        content_frame.pack(fill='both', expand=True)

        tk.Label(content_frame, text="Your assignments will appear here",
                 font=('Arial', 14), bg='white', fg='#7f8c8d').pack(pady=50)

    # ================== HELPER METHODS ==================
    def clear_window(self):
        """Clear all widgets from window"""
        for widget in self.root.winfo_children():
            widget.destroy()

    def clear_main_content(self):
        """Clear main content area"""
        if hasattr(self, 'main_content'):
            for widget in self.main_content.winfo_children():
                widget.destroy()

    def run(self):
        """Run the application"""
        self.root.mainloop()


# ================== RUN APPLICATION ==================
if __name__ == "__main__":
    # Create data directory if not exists
    if not os.path.exists('data'):
        os.makedirs('data')

    app = SimpleLMS()
    app.run()

