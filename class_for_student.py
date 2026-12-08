##creating class to make or create variable with unique datatype. it is basically the overview of what the created datatype variable while and object is the actual personality of what the class is creating

class Student:
  def __init__(self, name, major, cgp, is_on_probation):
    self.name = name
    self.major = major
    self.cgp = cgp
    self.is_on_probation = is_on_probation
  def __str__(self):
    return f'{self.name}, {self.major}, {self.cgp}, {self.is_on_probation}'