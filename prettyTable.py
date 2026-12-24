from prettytable import PrettyTable

table = PrettyTable()
table.add_column("Pokemon Name",["Pikachu", "Squirtle","Charmander"])
table.add_column("Type",["Electric","Fire","Water"])
table.align="l"
print(table)
print(table.align)


table1= PrettyTable()
table1.field_names=["Pokemon Name","Type"] #column header
table1.add_rows([["Pikachu","Electric"],["Squirtle","Fire"],["Charmander","Water"]])
print(table1)

table2=PrettyTable()
table2.add_column("Pokemon Name",["Type"])
table2.add_column("Pikachu",["Electric"])
table2.add_column("Squirtle",["Water"])
table2.add_column("Charmander",["Fire"])
[print(table2)]





