my_skills={
    'python':'88%',
    'JS':'55%',
    'msql':'77%',
}
def show_skills(**skills):
    print(type(skills))
    for skill , value in skills.items():
        print(f'{skill}>>>{value}')
show_skills(**my_skills)