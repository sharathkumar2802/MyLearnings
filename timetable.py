
# Python program to create a school timetable

class TimeTable:
    def __init__(self):
        self.days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        self.periods = ['9:00-10:00', '10:00-11:00', '11:15-12:15', '12:15-1:15', '2:00-3:00']
        self.subjects = ['Math', 'Science', 'English', 'History', 'Computer']
        self.timetable = {}

    def generate_timetable(self):
        # Initialize empty timetable
        for day in self.days:
            self.timetable[day] = {}
            for period in self.periods:
                # Simple rotation of subjects
                period_index = self.periods.index(period)
                day_index = self.days.index(day)
                subject_index = (period_index + day_index) % len(self.subjects)
                self.timetable[day][period] = self.subjects[subject_index]

    def display_timetable(self):
        print("\nSchool Timetable\n")
        # Print periods as header
        print("{:<10}".format("Day"), end="")
        for period in self.periods:
            print("{:<12}".format(period), end="")
        print("\n" + "="*70)

        # Print timetable content
        for day in self.days:
            print("{:<10}".format(day), end="")
            for period in self.periods:
                print("{:<12}".format(self.timetable[day][period]), end="")
            print()

def main():
    # Create timetable instance
    school_timetable = TimeTable()
    
    # Generate the timetable
    school_timetable.generate_timetable()
    
    # Display the timetable
    school_timetable.display_timetable()

if __name__ == "__main__":
    main()