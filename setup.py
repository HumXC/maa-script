from asst.asst import Asst


def setup(asst: Asst):
    asst.append_task("StartUp")
    asst.append_task(
        "Roguelike",
        {
            "theme": "JieGarden",
        },
    )
