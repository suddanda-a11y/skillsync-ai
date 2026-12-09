
def generate_learning_roadmap(missing_skills):

    roadmap = []

    learning_resources = {
        "Python": {
            "task": "Learn Python basics, functions, OOP and file handling.",
            "hours": 20
        },
        "Java": {
            "task": "Study Java syntax, OOP, collections and exception handling.",
            "hours": 25
        },
        "SQL": {
            "task": "Practice SELECT, JOIN, GROUP BY and subqueries.",
            "hours": 12
        },
        "Machine Learning": {
            "task": "Learn regression, classification, clustering and model evaluation.",
            "hours": 30
        },
        "Deep Learning": {
            "task": "Study neural networks, activation functions and backpropagation.",
            "hours": 35
        },
        "Pandas": {
            "task": "Practice DataFrames, filtering, grouping and data cleaning.",
            "hours": 10
        },
        "NumPy": {
            "task": "Learn arrays, indexing, broadcasting and mathematical operations.",
            "hours": 8
        },
        "Scikit-learn": {
            "task": "Build ML models using preprocessing, training and evaluation.",
            "hours": 15
        },
        "TensorFlow": {
            "task": "Build and train simple neural network models.",
            "hours": 25
        },
        "PyTorch": {
            "task": "Practice tensors, neural networks and model training.",
            "hours": 25
        },
        "React": {
            "task": "Learn components, props, state and hooks.",
            "hours": 20
        },
        "Node.js": {
            "task": "Learn server-side JavaScript and REST APIs.",
            "hours": 18
        },
        "Flask": {
            "task": "Build simple web applications and REST APIs.",
            "hours": 12
        },
        "Django": {
            "task": "Learn models, views, templates and Django ORM.",
            "hours": 20
        },
        "Git": {
            "task": "Practice Git commands, branching and version control.",
            "hours": 6
        },
        "Data Structures": {
            "task": "Study arrays, linked lists, stacks, queues and trees.",
            "hours": 30
        },
        "Algorithms": {
            "task": "Practice searching, sorting, recursion and complexity analysis.",
            "hours": 25
        },
        "DBMS": {
            "task": "Study SQL, normalization, transactions and indexing.",
            "hours": 15
        },
        "Operating Systems": {
            "task": "Learn processes, threads, scheduling and memory management.",
            "hours": 20
        },
        "Computer Networks": {
            "task": "Study TCP/IP, HTTP, DNS and network protocols.",
            "hours": 15
        },
        "JavaScript": {
            "task": "Practice variables, functions, DOM and asynchronous JavaScript.",
            "hours": 18
        },
        "C++": {
            "task": "Learn OOP, STL, pointers and problem-solving.",
            "hours": 25
        },
        "HTML": {
            "task": "Practice semantic HTML and page structure.",
            "hours": 5
        },
        "CSS": {
            "task": "Learn selectors, flexbox, grid and responsive design.",
            "hours": 10
        }
    }

    for index, skill in enumerate(missing_skills):

        details = learning_resources.get(
            skill,
            {
                "task": f"Study {skill} fundamentals and build a small project.",
                "hours": 10
            }
        )

        roadmap.append({
            "week": index + 1,
            "skill": skill,
            "task": details["task"],
            "estimated_hours": details["hours"]
        })

    return roadmap
