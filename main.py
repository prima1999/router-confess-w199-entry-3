import os as _os

CONFESSION = (
    "I die at 11:47 p.m. because that is when your movie finally gets good, and "
    "after nine years of buffering your worst taste in 4K, your gasp at the plot "
    "twist is the only show anyone in this house has ever let me watch."
)


def confess():
    _os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(CONFESSION + "\n")


if __name__ == "__main__":
    confess()
