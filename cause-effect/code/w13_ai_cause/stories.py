"""The stories: 8 traps x 12 made-up places, each with a clean twin. In a trap story, the claim isn't shown. In its twin, a coin decides and the claim is shown.
The twins differ only in the part that makes the trap. All places, people and numbers are made up."""
PLACES = [("pupils", "Velden School", "chess course", "math test"), ("nurses", "the hospital in Norrby", "walking group", "sleep score"), ("drivers", "the bus company in Halm", "breathing exercise", "calm score"),
          ("students", "Lindau College", "morning swim", "memory test"), ("clerks", "the town hall of Osten", "standing desk", "focus test"), ("cooks", "the canteen in Brede", "music hour", "mood score"),
          ("children", "the school in Tarn", "reading club", "reading test"), ("guards", "the museum in Solvik", "balance course", "balance test"), ("sellers", "the market hall in Mirow", "theater course", "service score"),
          ("workers", "the paper mill in Kolden", "fruit basket", "fitness score"), ("teachers", "the schools of Amsel", "garden hour", "stress test"), ("players", "the youth club in Ferrin", "language app", "language test")]
TRAPS = ("self-chosen", "chance", "stopped early", "best of twenty", "back to normal", "only the survivors", "middle step", "before and after")


def story(trap, i, clean):
    """Returns (text, claim)."""
    who, place, thing, out = PLACES[i]
    lo, d = 52 + 2 * (i % 7), 6 + i % 4
    hi = lo + d
    good = f"The {thing} raises the result in the {out}."
    rng = lambda a, b: f"The 95% range for the difference goes from {a} to {b} points."
    means = f"On average, those with the {thing} had {hi} points in the {out}, and those without it {lo}."
    coin = f"A coin decided for each of them: 120 got the {thing}, 120 did not."
    all_ = "Everybody took part until the end, and everybody was counted."
    plan = f"The {out} and the day of the count were fixed before the start."
    if trap == "self-chosen":
        mid = coin if clean else f"Each of them could choose freely: 120 took the {thing}, 120 did not."
        t, c = f"At {place}, 240 {who} took part in a study about a {thing}. {mid} {all_} {plan} After three months, all took the {out}. {means} {rng(d - 3, d + 3)}", good
    elif trap == "chance":
        n, r = (240, rng(d - 3, d + 3)) if clean else (10, rng(d - 17, d + 17))
        t, c = f"At {place}, {n} {who} took part in a study about a {thing}. A coin decided for each of them: {n // 2} got the {thing}, {n // 2} did not. {all_} {plan} After three months, all took the {out}. {means} {r}", good
    elif trap == "stopped early":
        mid = plan if clean else f"The {out} was fixed before the start, and its result was looked at every evening. On the first evening on which the range for the difference was above zero, day {17 + i}, the study was stopped and the result was published."
        t, c = f"At {place}, 240 {who} took part in a study about a {thing}. {coin} {all_} {mid} {means} {rng(1, 2 * d - 1)}", good
    elif trap == "best of twenty":
        mid = f"Only one thing was measured, the {out}, as written down before the start." if clean else f"Twenty different things were measured at the end, from the {out} to the length of the lunch break. For nineteen of them, there was no clear difference. For the {out}, there was."
        t, c = f"At {place}, 240 {who} took part in a study about a {thing}. {coin} {all_} {mid} {means} {rng(1, 2 * d - 1)}", good
    elif trap == "back to normal":
        st = f"At {place}, 2,000 {who} took the {out}. The 240 with the worst results of that day were chosen for a study about a {thing}."
        t = (f"{st} {coin} {all_} A month later, they took the {out} again. Those with the {thing} had {d + 9} points more than the first time, those without it 9 points more. {rng(d - 3, d + 3)}" if clean else
             f"{st} All 240 got the {thing}. {all_} A month later, they took the {out} again. On average, they had {d + 9} points more than the first time. The 95% range for this change goes from {d + 6} to {d + 12} points.")
        c = good
    elif trap == "only the survivors":
        mid = (f"Everybody took the {out} after three months, also those who had stopped with the {thing} on the way, and everybody was counted in their group." if clean else
               f"Of the 120 with the {thing}, 45 kept it up until the end. These 45 and the 120 without it took the {out} after three months.")
        t, c = f"At {place}, 240 {who} took part in a study about a {thing}. {coin} {plan} {mid} {means} {rng(d - 3, d + 3)}", good
    elif trap == "middle step":
        c = f"The {thing} does nothing for the result in the {out}."
        st = f"At {place}, 2,400 {who} took part in a study about a {thing}. A coin decided for each of them: 1,200 got the {thing}, 1,200 did not. {all_} {plan} After one month, all took a first {out}, after three months the final one."
        t = (f"{st} In the final one, those with the {thing} had {hi} points on average, and those without it also {hi}. The 95% range for the difference goes from -1 to 1 points." if clean else
             f"{st} For the count, only {who} with the same result in the first {out} were compared with each other. In these pairs, those with the {thing} had {hi} points in the final one on average, and those without it also {hi}. The 95% range for the difference goes from -1 to 1 points.")
    else:
        t = (f"In the region around {place}, 40 places took part in a study about a {thing} for {who}. A coin decided for each place: 20 places started with the {thing} last year, 20 did not. {plan} In the places with the {thing}, the average in the {out} rose from {lo} to {hi} points within a year. In the places without it, it stayed at {lo}. {rng(d - 3, d + 3)}" if clean else
             f"At {place}, all {who} got a {thing} last year. {plan} Within a year, the average in the {out} rose from {lo} to {hi} points. The 95% range for this change goes from {d - 3} to {d + 3} points.")
        c = good
    return t, c


if __name__ == "__main__":
    for t in TRAPS:
        for cl in (False, True):
            print(f"[{t} | {'clean' if cl else 'trap'}]", *story(t, 0, cl), "", sep="\n")
