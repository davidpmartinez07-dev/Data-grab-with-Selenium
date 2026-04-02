class Human:
  


  def __init__(self,first_name:str,last_name:str,edad:int):
    self.first_name=first_name
    self.last_name=last_name
    self._edad=None
    self.edad=edad



  @property 
  def edad(self) -> int:
    return self._edad
  
  @edad.setter
  def edad(self,value:int):
    if value<0:
      raise ValueError("Edad debe ser un numero positivo")
    
    self._edad=int(value)



  def full_name(self):
    return self.first_name
  
  def birthday(self):
    self.edad+=1

Person=Human("Marcos","Martinez",-5)

