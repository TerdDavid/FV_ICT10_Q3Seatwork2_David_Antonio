from pyscript import document, display 

def team(e):
    yn_yes = document.querySelector('input[name="yn"][value="Yes"]:checked')
    med_yes = document.querySelector('input[name="medical"][value="Yes"]:checked')
    grade = document.getElementById("Grade").value
    section = document.getElementById("Section").value
    yn_no = document.querySelector('input[name="yn"][value="No"]:checked')
    med_no = document.querySelector('input[name="medical"][value="No"]:checked')

   
    if yn_yes and med_yes and grade in ["7", "8", "9", "10"] and section in ["Emerald"]:
        display(f"You are qualified to join a team! Grade: {grade}, Section: {section}, Team: Hornets", target="team-output")
    if yn_yes and med_yes and grade in ["7", "8", "9", "10"] and section in ["Ruby"]:
        display(f"You are qualified to join a team! Grade: {grade}, Section: {section}, Team: Tigers", target="team-output")
    if yn_yes and med_yes and grade in ["7", "8", "9", "10"] and section in ["Sapphire"]:
        display(f"You are qualified to join a team! Grade: {grade}, Section: {section}, Team: Bears", target="team-output")
    if yn_yes and med_yes and grade in ["7", "8", "9", "10"] and section in ["Topaz"]:
        display(f"You are qualified to join a team! Grade: {grade}, Section: {section}, Team: Bulldogs", target="team-output")
    if yn_yes and med_yes and grade in ["7", "8", "9", "10"] and section in ["Jade"]:
        display(f"You are qualified to join a team! Grade: {grade}, Section: {section}, Team: Bulldogs", target="team-output")
    if yn_no or med_no or grade not in ["7", "8", "9", "10"] or section not in ["Emerald", "Ruby", "Sapphire", "Topaz", "Jade"]:
        display("You are not qualified to join a team.", target="team-output")  