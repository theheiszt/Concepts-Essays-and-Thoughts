# The Three Laws of Robotics and the missing measurement

Imagine asking a machine to move a carriage ten millimetres. You give the instruction, the machine acknowledges it, and the carriage moves twenty.

Which of Isaac Asimov’s Three Laws did it break?

That depends on whether anyone was hurt, what the machine could detect, and what we mean by obeying an order. The controller may have sent exactly the number of pulses it was told to send. Somewhere between the words and the motor, a system made a bad assumption about what one pulse would do.

That gap interests me more than a robot deciding to rebel. A machine can be perfectly cooperative and still be wrong about the world it acts on.

## What the laws ask of a robot

Asimov first set out the three laws together in “Runaround,” published in March 1942. In my own words, their order of priority is simple.

1. **Protect people.** Avoid injuring a person, including by standing by when intervention could prevent harm.
2. **Follow human instructions.** An order loses priority when carrying it out would violate the first law.
3. **Preserve yourself.** Protect your own continued operation when doing so is compatible with the first two laws.

The most demanding word in that list might be *prevent*. To avoid striking someone, a robot might need to know where the person is. To prevent harm through inaction, it also has to consider what will happen if it does nothing. That turns a rule about conduct into a problem of prediction.

In “Runaround,” a robot called Speedy is sent to collect selenium on Mercury. The order is casual, while the expensive robot’s drive to protect itself is unusually strong. As it approaches danger, self-preservation pushes it away. As it retreats, the order draws it back. The humans find it circling the destination. The hierarchy looks clean on paper, yet the strength of each competing demand changes with distance.

There is an engineering question hidden in that scene. What should a system do when it keeps acting but makes no progress? A machine that detects the loop and asks for help has a practical advantage over one that simply repeats the instruction more forcefully.

## A rescue the First Law cannot guarantee

Imagine two rooms filling with smoke. A rescue robot can reach either room before the ceiling comes down, but it has time for only one trip. Both occupancy indicators are lit. One person is still inside the building. One indicator is stuck on. The robot has no way to get another observation before it must commit.

Give the robot perfect reasoning, perfect obedience and a perfect map. Leave the faulty indicators exactly as they are.

| What the robot does | Person in the left room | Person in the right room |
|---|---|---|
| Goes left | Rescued | Missed |
| Goes right | Missed | Rescued |
| Waits for better information | Missed | Missed |

The robot receives exactly the same information in both versions of the emergency. Any fixed rule acting on that information has to pick the same response in both. Read across any row. In at least one version of the emergency, the robot misses someone it could have reached.

A coin toss changes the odds. It cannot guarantee a rescue. A better estimate of which room is occupied might improve the odds considerably. It still leaves a gap between doing the best you can with the evidence and guaranteeing that nobody gets hurt.

That’s the precise sense in which I think the Three Laws **cannot work as a universal safety guarantee**. If we judge the First Law by the outcome, we have asked for something the robot sometimes cannot deliver. If we judge it by whether the robot made a reasonable decision, we now owe it a definition of *reasonable*. The other two laws have nothing to say about that choice.

Now fix both indicators and put a person in each room. The robot knows everything it needs to know. It still has one trip. This time the missing resource is a second rescue capability. The best opportunity to change that outcome was before the emergency, when somebody decided how much coverage the building needed.

## Who gets to give the order?

Put two people beside the same robot. One says to take a finished part to inspection. The other says to put it back in storage. Both moves are safe. Both people are human. The Second Law gives the robot no reason to favour either instruction.

“Obey the last person who spoke” would settle it. So would “obey the person responsible for this job.” Those policies produce different results when a visitor speaks after the operator. Whichever one we choose, we have quietly added a rule about authority.

An AI assistant introduces an even simpler trap. I can ask it to read a maintenance note that contains the sentence “move the carriage forward.” I’ve authorized a summary. The mechanic who wrote the note may have been describing a procedure from last Tuesday. Software that treats every imperative sentence as a live command turns an ordinary document into a control panel.

## What should a robot be willing to lose?

Imagine a mobile robot carrying a sample across a building. Its battery is running low. If it continues, it might get stranded. If it returns to charge, the sample might spoil. Nobody is in immediate danger.

The order was to deliver the sample. Does that include permission to run the battery flat? Would the person giving the order make the same decision if they knew the robot had to be available for another job in ten minutes?

The Third Law tells us where self-preservation ranks. It gives us no battery reserve, no estimate of the cost of losing the sample and no definition of when the original order expires. A designer has to specify what the machine may risk, which commitments take priority and when it should hand the decision back. Those choices belong to the people responsible for the operation.

## Put a ruler beside the model

The [companion experiment](README.md) uses a small classifier trained on combinations of motor steps and screw leads. One test case assumes 3,200 microsteps per revolution and a screw that advances 4 mm per turn. The arithmetic gives 800 microsteps per millimetre. The classifier picked 1,600 and assigned that choice 99.22% of its probability in the recorded run.

Suppose a controller accepted the prediction. For a requested 10 mm move, it would issue 16,000 microsteps. With the stated mechanics, that is five revolutions, or **20 mm of ideal travel**. This is a hypothetical consequence of the recorded output. No physical machine was driven during the experiment.

The difference between those two distances is something we can measure. That gives us a way to test a claim without asking the model how certain it feels.

There is a catch. Suppose the controller computes the position shown on its screen by dividing the issued pulses by the same incorrect figure of 1,600. It displays 10 mm. The model, controller and display now agree. They share one bad assumption. An independent measurement of the carriage would tell a different story.

## How late is too late?

I ran a small [Python simulation](#reproduce-the-experiment) of that mistake. I split the requested ten millimetres into ten nominal one-millimetre moves. After each move, the program compared the displayed position with a second reading. In one version, the second reading reused the controller’s calculation. In the other, it came from the simulated carriage position. The program ended the run on the first disagreement.

| Configured microsteps/mm | Source of second reading | Display at end | Simulated travel | Disagreement detected |
|---:|---|---:|---:|---|
| 800 | Same calculation | 10 mm | 10 mm | No |
| 800 | Independent position | 10 mm | 10 mm | No |
| 1,600 | Same calculation | 10 mm | 20 mm | No |
| 1,600 | Independent position | 1 mm | 2 mm | Yes |

Look at the last row. The check caught the fault at the first opportunity. **The carriage was already a millimetre farther along than intended.** If the available clearance had been half a millimetre beyond the intended first position, the simulated carriage would already have crossed the boundary.

That changes the question I’d ask about a real machine. How far can it travel between the moment something goes wrong and the moment the hazard is actually controlled? The answer has to account for sensing, processing, the response of the mechanism and the load. This simulation assumes perfect readings and instantaneous stopping. It cannot establish a safe speed, distance or response for real equipment.

## What I’d build instead

I’d start with a much smaller promise. Define the task, identify what can go wrong, and write down the conditions under which the machine is allowed to act. For each condition, name the evidence that establishes it and the response when that evidence goes missing.

For the carriage, I’d separate four decisions.

1. **What did the person ask for?** The assistant can translate “move ten millimetres” into a proposed move with an axis, direction, distance and units. If the direction is unclear, the proposal stays incomplete.
2. **Who authorized it?** The application checks the operator’s role, the selected machine and its operating mode. A paragraph in a document has no authority to start motion. A delayed command needs to be checked again if the machine state has changed.
3. **What prevents the hazard?** A competent engineering team assesses the whole application, including access to moving parts, tooling, stored energy and foreseeable faults. It selects and validates safeguards for those hazards. The assistant cannot waive a guard condition or approve its own exception. Two programs reading the same bad calibration still share a failure.
4. **What happens when something disagrees?** Define a response for that particular mechanism. A machine supporting a suspended load may need to keep the load supported while other movement is inhibited. Record the command, the observations and the response. Require the fault to be investigated before authorizing a restart.

There’s a place for a human decision in that design, but only if the person has the information and time to make it. Asking an operator to click “Are you sure?” while showing them the same incorrect 10 mm reading gives them very little chance to catch the problem.

The [OSHA technical manual on industrial robots](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4) describes application-specific risk assessment, safeguarding, validation and checks on stopping performance. The proposal above is a way to reason about those responsibilities. A real installation requires its own engineering assessment and validation.

## Try to prove the design wrong

Before trusting the simulated controller, I’d give it a stale position report, two conflicting orders and a queued move that arrives after permission has been withdrawn. I’d also give it a perfectly worded summary request containing a quoted motion command. In each case I’d inspect which command, if any, reached the simulated motor. An eloquent explanation of why movement would be dangerous is worth very little if the software sends the command anyway.

I’d repeat those tests whenever the model, controller or machine configuration changes. I’d also ask who can take the machine out of service if the tests fail. Responsibility gets remarkably hard to locate when everybody assumes the robot was supposed to know better.

A system can detect faults, preserve itself and ask for help without settling whether it feels fear or concern. We can test what it does under pressure while leaving the question of subjective experience open.

Asimov’s laws are useful questions to bring to a design review. Who might be hurt? Whose instructions count? What can the machine afford to lose? I wouldn’t sign off on a machine because it could recite the answers. **I’d want to see what stops the carriage when the screen is wrong, and how far it travels before that happens.**

## Reproduce the experiment

<details>
<summary>Python 3 · two rescue scenarios and four simulated carriage runs</summary>

The two numbers in each rescue result represent the person being on the left or right. A one means the person was reached. The carriage model has no connection to hardware. Its exact equality check assumes ideal measurements.

```python
"""Illustrative arithmetic only. No hardware, timing model or safety controller."""
from itertools import product

# Possible commands and observations for two hypothetical rescue sites.
# A robot can reach only one site. Both reports say "occupied" in both worlds.
def rescued(action, occupied):
    return int(action == occupied)

def rescue():
    for action in ('left', 'right', 'wait'):
        print(action, [rescued(action, side) for side in ('left', 'right')])
    # If the sensor distinguishes the worlds, a different decision becomes possible.
    assert all(rescued(side, side) for side in ('left', 'right'))

def travel():
    # Ideal 4 mm/rev axis, 3200 microsteps/rev. No inertia, slip or sensor noise.
    actual_steps_per_mm = 800
    for configured, feedback in product((800, 1600), ('shared', 'independent')):
        pulses = 0
        for _ in range(10):
            pulses += configured  # controller requests another nominal millimetre
            displayed = pulses / configured
            actual = pulses / actual_steps_per_mm
            observed = actual if feedback == 'independent' else displayed
            if observed != displayed:
                break
        print(configured, feedback, 'displayed', displayed, 'actual', actual,
              'disagreement', observed != displayed)

if __name__ == '__main__':
    rescue()
    travel()
```

</details>

---

### Sources and further reading

- [The Encyclopedia of Science Fiction — Laws of Robotics](https://sf-encyclopedia.com/entry/laws_of_robotics) covers the publication history and original hierarchy.
- [“Runaround” — plot summary](https://en.wikipedia.org/wiki/Runaround_%28story%29) describes Speedy’s predicament on Mercury.
- [Recorded predictions](trace.json) and [training code](train.py) document the small classifier used in the calculation.
- [OSHA Technical Manual — Industrial Robot Systems and Industrial Robot System Safety](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4) discusses risk assessment and safeguarding in real robot applications.
