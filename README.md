![CI](https://github.com/Valerii-Oliinyk/dm-assistant/actions/workflows/ci.yml/badge.svg)

# dm-assistant
Dungeon Master's Assistant for running games in Obsidian.

I came up with this solution based on my experience running games, when you don’t have enough time or energy to search through your notes for the right character, to quickly recall the name of their dog, to look up notes on a location that came up in conversation, or to interrupt the narrative and dig through playlists just to find the right music. I’ve always wanted to have everything right at my fingertips so I could fully focus on the game with the players and not get distracted by searching for anything.
So I thought it would be great to have just a couple of buttons that would instantly open and do everything I’m talking about. That’s how I came up with the Dungeon Master’s Assistant.

The way this works is that the app !locally! listens to and remembers what the GM and players are currently saying (without transmitting any voice recordings, notes, or anything else anywhere) and only performs the corresponding action when the appropriate button is pressed.

Initially, only these buttons will be added:
* Character—opens a note about the character being discussed.
* Location—opens the location map if available, or opens a map showing that location and zooms in on it.
* Music—selects the current mood of the scene and plays the playlist you’ve chosen to match that mood. (Currently, only locally stored tracks are supported. In the future, I plan to add support for streaming platforms.)

I also want to develop this project for my portfolio, and I’m committed to building it without using an LLM to write code, since I want to figure everything out on my own and don’t want to include a project I didn’t write myself in my portfolio.

*P.S. This isn’t the final description of the project, as development is actively underway and many details will be added later.
