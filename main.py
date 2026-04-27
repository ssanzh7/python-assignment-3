import os
import csv
import json

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        print(f"Error: {self.filename} not found")
        return False

    def create_output_folder(self, folder):
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Folder created: {folder}")
        else:
            print(f"Folder exists: {folder}")

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, mode='r', encoding='utf-8-sig') as file:
                self.students = list(csv.DictReader(file))
                print(f"Loaded {len(self.students)} students")
                return self.students
        except Exception as e:
            print(f"Load error: {e}")
            return []

    def preview(self, n=5):
        print(f"First {n} rows:")
        for s in self.students[:n]:
            sid = s.get('student_id', 'N/A')
            age = s.get('age', 'N/A')
            gender = s.get('gender', 'N/A')
            country = s.get('country', 'N/A')
            gpa = s.get('GPA', 'N/A')
            print(f"{sid}, {age}, {gender}, {country}, GPA: {gpa}")

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        gpas = []
        high_performers = 0
        for s in self.students:
            try:
                val = float(s.get('GPA', 0))
                gpas.append(val)
                if val > 3.5:
                    high_performers += 1
            except (ValueError, TypeError):
                continue

        if not gpas:
            return {}

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(gpas),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": high_performers
        }

        f1 = len(list(filter(lambda x: float(x.get('GPA', 0)) > 3.8, self.students)))
        m1 = list(map(lambda x: float(x.get('GPA', 0)), self.students))[:5]
        f2 = len(list(filter(lambda x: float(x.get('study_hours_per_day', 0)) > 4, self.students)))

        print(f"GPA > 3.8 count: {f1}")
        print(f"First 5 GPA values: {m1}")
        print(f"Study > 4h count: {f2}")
        return self.result

    def print_results(self):
        if self.result:
            print("Analysis Summary:")
            for k, v in self.result.items():
                print(f"{k}: {v}")

class ResultSaver:
    def __init__(self, result, path):
        self.result = result
        self.path = path

    def save_json(self):
        try:
            with open(self.path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"Results saved to: {self.path}")
        except Exception as e:
            print(f"Save error: {e}")

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base, 'students.csv')
    output_dir = os.path.join(base, 'output')
    output_file = os.path.join(output_dir, 'result.json')

    fm = FileManager(input_path)
    if not fm.check_file():
        return
    fm.create_output_folder(output_dir)

    dl = DataLoader(input_path)
    data = dl.load()
    if not data:
        return
    dl.preview()

    da = DataAnalyser(data)
    da.analyse()
    da.print_results()

    rs = ResultSaver(da.result, output_file)
    rs.save_json()

if __name__ == "__main__":
    main()