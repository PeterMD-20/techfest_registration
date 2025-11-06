print("Welcome to SMIT TechFest! \nEvent organized by Peter Manuel Dexter C. Somcio of APPDAET BTCS1\n")


participantsNo = int(input("How many participants will register? "))

if participantsNo < 1: #if number of participants less than 1, stop program
    print("Invalid number of participants.")
    exit()

participants = []
tracks = set([])

for i in range(participantsNo):
    name = input("Enter Participant name: ")
    track = input("Enter Participant track: ")
    participant = {"name": name, "track": track}
    participants.append(participant)
    tracks.add(track)

#Prints list of registered participant names and tracks
print("\nRegistered Participants:")
idx = 0
for participant in participants:
    idx += 1
    print(f"{idx}. {participant['name']} - {participant['track']}")

print("\nTracks offered in this event:", end=' ')
print(", ".join(tracks))

if len(tracks) < 2:
    print("Not enough variety in tracks.")

seen = set()
duplicates = set()

for participant in participants:
    name = participant['name']
    if name in seen:
        duplicates.add(name)
    else:
        seen.add(name)

print("\nDuplicate names found: ", end='')
print(", ".join(duplicates))

trackcounts = {}

for participant in participants:
    track = participant['track']
    if track in trackcounts:
        trackcounts[track] += 1
    else:
        trackcounts[track] = 1

print("\nParticipants per Track: ")
for track in trackcounts:
    print(f"{track}: {trackcounts[track]}")