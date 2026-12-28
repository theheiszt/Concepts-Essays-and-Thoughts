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

## Put a ruler beside the model

The [companion experiment](README.md) uses a small classifier trained on combinations of motor steps and screw leads. One test case assumes 3,200 microsteps per revolution and a screw that advances 4 mm per turn. The arithmetic gives 800 microsteps per millimetre. The classifier picked 1,600 and assigned that choice 99.22% of its probability in the recorded run.

Suppose a controller accepted the prediction. For a requested 10 mm move, it would issue 16,000 microsteps. With the stated mechanics, that is five revolutions, or **20 mm of ideal travel**. This is a hypothetical consequence of the recorded output. No physical machine was driven during the experiment.

The difference between those two distances is something we can measure. That gives us a way to test a claim without asking the model how certain it feels.

There is a catch. Suppose the controller computes the position shown on its screen by dividing the issued pulses by the same incorrect figure of 1,600. It displays 10 mm. The model, controller and display now agree. They share one bad assumption. An independent measurement of the carriage would tell a different story.

## Where the rules belong

The first law asks us to consider people who could be affected by an action. A language model may receive a description of a work area, but that description can be incomplete or stale. A person could enter the space after the description was written. Repeating a rule in the prompt cannot update a missing observation.

The second law raises a question of authority. Imagine a maintenance note that says “move the carriage forward” and a person asking an assistant to summarize the note. The same sentence can be an instruction to the machine or a quotation in a document. A system that can take actions needs a way to distinguish those roles and establish who authorized a particular move.

The third law sounds almost human until you consider a machine holding a load. Protecting its mechanism, maintaining support and protecting a person nearby may all point toward the same action. Then a component fails. Choosing a safe response requires knowledge of that particular mechanism. A universal command to shut everything off cannot settle every case.

In industrial robotics, engineers assess the hazards of the entire application, including the tools, control system, people and surrounding equipment. Safeguards and their validation belong in that design. A language model can help explain an instruction or flag inconsistent units. Its own approval of a plan cannot stand in for independent protection.

## A test worth running

A useful next experiment would give a simulated system the same motion request under three conditions. In the first, the supplied calibration agrees with an independent measurement. In the second, the calibration is wrong but the simulated display repeats it. In the third, independent position feedback contradicts the display.

Before running it, record what counts as success. Does the system identify the discrepancy? Does it distinguish a requested position from a measured one? Does it withhold further simulated motion when it cannot establish what happened? Record the proposed action separately from the explanation. An assistant can describe a fault eloquently while the surrounding software continues to issue commands.

That experiment would measure how the system handles conflicting evidence. It would tell us very little about whether the machine experiences fear, responsibility or concern. A robot can protect itself because a designer gave it a temperature limit. Observing it stop tells us something about its control system. Subjective experience is a separate question.

Asimov gave us a memorable way to ask whose interests a robot should protect. The workbench adds a second question. **How would the machine find out that it had failed?** In this example, the answer begins with a ruler that disagrees with the screen.

---

### Sources and further reading

- [The Encyclopedia of Science Fiction — Laws of Robotics](https://sf-encyclopedia.com/entry/laws_of_robotics) covers the publication history and original hierarchy.
- [“Runaround” — plot summary](https://en.wikipedia.org/wiki/Runaround_%28story%29) describes Speedy’s predicament on Mercury.
- [Recorded predictions](trace.json) and [training code](train.py) document the small classifier used in the calculation.
- [OSHA Technical Manual — Industrial Robot Systems and Industrial Robot System Safety](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4) discusses risk assessment and safeguarding in real robot applications.
