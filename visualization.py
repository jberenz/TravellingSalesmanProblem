import matplotlib.pyplot as plt

def plot_route(route, coords, title):

    latitudes = [coords[c][0] for c in route] + [coords[route[0]][0]]
    longitudes = [coords[c][1] for c in route] + [coords[route[0]][1]]

    plt.figure(figsize=(10, 7))

    # Pfeile (unverändert)
    for i in range(len(route)):
        plt.arrow(
            longitudes[i],
            latitudes[i],
            longitudes[i + 1] - longitudes[i],
            latitudes[i + 1] - latitudes[i],
            length_includes_head=True,
            head_width=0.02,
            head_length=0.02,
            linewidth=1.5,
            color="black"
        )

    start_city = route[0]

    # NEU: schwarze Punkte für alle Städte außer Start
    for city in route[1:]:
        plt.scatter(
            coords[city][1],
            coords[city][0],
            color="black",
            s=30
        )
        plt.text(coords[city][1], coords[city][0], city, fontsize=9)

    # GEÄNDERT: Startpunkt kleiner & lila
    plt.scatter(
        coords[start_city][1],
        coords[start_city][0],
        color="purple",
        s=80,
        label="Start"
    )
    plt.text(
        coords[start_city][1],
        coords[start_city][0],
        start_city,
        fontsize=10,
        fontweight="bold"
    )

    plt.title(title)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.legend()
    plt.grid(True)
    plt.show()
