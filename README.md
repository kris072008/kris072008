<img src="banner.svg" width="100%" alt="Krishna Mahajan. Robots, simulators, terminal tools. Robotics and AI student, Singapore." />

I'm a second-year Robotics and AI student at the University of Hertfordshire, studying at PSB Academy in Singapore. I build robots and small tools that make robotics easier to see, and I contribute to open-source robotics software.

**10 pull requests merged** into [Webots](https://github.com/cyberbotics/webots) and [ros-blessed](https://github.com/transitiverobotics/ros-blessed) · [LinkedIn](https://www.linkedin.com/in/krishna-mahajan-308066411) · [Play my backgammon game in your browser](https://kris072008.itch.io/backgammon-ai)

## Today's maze

<a href="scripts/daily_maze.py"><img src="maze.svg" width="100%" alt="Today's maze: a robot searches with A* and drives the shortest path" /></a>

A new maze is generated every day. The teal squares are the cells A* checks, and the yellow line is the path it finds. A GitHub Action draws it each morning, and you can read the [code](scripts/daily_maze.py).

## Try one in 30 seconds

No robot needed. With [uv](https://docs.astral.sh/uv/) and Git installed, paste one line:

```bash
uvx --from git+https://github.com/kris072008/slamscope slamscope
```

```bash
uvx --from git+https://github.com/kris072008/pathviz pathviz maze
```

```bash
uvx --from git+https://github.com/kris072008/serialscope serialscope --demo
```

```bash
uvx --from git+https://github.com/kris072008/termsim termsim pyramid
```

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/kris072008/slamscope"><img src="https://raw.githubusercontent.com/kris072008/slamscope/HEAD/docs/screenshot.svg" width="100%" alt="slamscope showing a robot's true path beside the map it has built" /></a>
<br /><b><a href="https://github.com/kris072008/slamscope">slamscope</a></b><br />
Watch a robot map a place and work out where it is.
</td>
<td width="50%" valign="top">
<a href="https://github.com/kris072008/pathviz"><img src="https://raw.githubusercontent.com/kris072008/pathviz/HEAD/docs/screenshot.svg" width="100%" alt="pathviz running four pathfinding algorithms side by side" /></a>
<br /><b><a href="https://github.com/kris072008/pathviz">pathviz</a></b><br />
Race A*, Dijkstra and D* Lite, and draw walls while they run.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/kris072008/serialscope"><img src="https://raw.githubusercontent.com/kris072008/serialscope/HEAD/docs/screenshot.svg" width="100%" alt="serialscope plotting live sensor values" /></a>
<br /><b><a href="https://github.com/kris072008/serialscope">serialscope</a></b><br />
Live plots from your Arduino or STM32, saved to CSV.
</td>
<td width="50%" valign="top">
<a href="https://github.com/kris072008/termsim"><img src="https://raw.githubusercontent.com/kris072008/termsim/HEAD/docs/screenshot.svg" width="100%" alt="termsim showing physics shapes drawn with braille dots" /></a>
<br /><b><a href="https://github.com/kris072008/termsim">termsim</a></b><br />
A physics sandbox drawn with braille dots. Fling balls with your mouse.
</td>
</tr>
</table>

## Open source

**[Webots](https://github.com/cyberbotics/webots)**, the open-source robot simulator by Cyberbotics. 8 merged pull requests, including:

- Robot connectors sometimes came apart right after locking. The cause was uninitialized memory. [#7120](https://github.com/cyberbotics/webots/pull/7120)
- Connectors didn't line up properly after snapping together. [#7125](https://github.com/cyberbotics/webots/pull/7125)
- Changing a running camera's projection crashed Webots on Windows. [#7122](https://github.com/cyberbotics/webots/pull/7122)
- The Windows build and packaging were broken. [#7115](https://github.com/cyberbotics/webots/pull/7115), [#7116](https://github.com/cyberbotics/webots/pull/7116)

**Recently merged** (updated every day):

<!-- RECENT-PRS:START -->
- [Test the e\-stop, bumper and BMS handlers on real rclpy nodes](https://github.com/Agroecology-Lab/Sowbot/pull/225) in **Agroecology-Lab/Sowbot**, 2026-12-22
- [Fix a crash when a field change regenerates a PROTO deleting the fields being updated](https://github.com/cyberbotics/webots/pull/7212) in **cyberbotics/webots**, 2026-12-19
- [Update the field editor when the selected field is changed by the simulation](https://github.com/cyberbotics/webots/pull/7206) in **cyberbotics/webots**, 2026-12-19
- [Fix the cache test failing when cyberbotics.com cannot be reached](https://github.com/cyberbotics/webots/pull/7217) in **cyberbotics/webots**, 2026-12-19
- [Fix force TouchSensor returning 0 when it is the end point of a joint](https://github.com/cyberbotics/webots/pull/7213) in **cyberbotics/webots**, 2026-12-18
<!-- RECENT-PRS:END -->

[See all my Webots pull requests](https://github.com/cyberbotics/webots/pulls?q=is%3Apr+author%3Akris072008+is%3Amerged)

**[ros-blessed](https://github.com/transitiverobotics/ros-blessed)**, a terminal toolbox for ROS by Transitive Robotics. 2 merged pull requests:

- Added ROS 2 support. [#5](https://github.com/transitiverobotics/ros-blessed/pull/5)
- Moved the whole interface to Ink, which is React for the terminal. [#6](https://github.com/transitiverobotics/ros-blessed/pull/6)
- In review: calling ROS services with arguments from a built-in JSON editor. [#8](https://github.com/transitiverobotics/ros-blessed/pull/8)

**[PerceptionMetrics](https://github.com/JdeRobot/PerceptionMetrics)** by JdeRobot. I tested a fix for Apple GPUs on an M4 Mac and found a bug in how it picked the device, which the author then fixed. [#705](https://github.com/JdeRobot/PerceptionMetrics/pull/705)

## More things I've built

<table>
<tr>
<td width="50%" valign="top">
<a href="https://kris072008.itch.io/backgammon-ai"><img src="https://raw.githubusercontent.com/kris072008/backgammon-ai/HEAD/docs/gameplay.gif" width="100%" alt="Two AI players in a game of backgammon" /></a>
<br /><b><a href="https://github.com/kris072008/backgammon-ai">backgammon-ai</a></b><br />
Play four computer opponents, and see why they make each move.
</td>
<td width="50%" valign="top">
<a href="https://github.com/kris072008/firefly-brain"><img src="https://raw.githubusercontent.com/kris072008/firefly-brain/HEAD/ghostty/demo.gif" width="100%" alt="Fruit-fly neurons glowing behind a terminal window" /></a>
<br /><b><a href="https://github.com/kris072008/firefly-brain">firefly-brain</a></b><br />
A fruit-fly brain simulation that glows behind your terminal.
</td>
</tr>
</table>

- **[econexus](https://github.com/kris072008/econexus)**: a small waste-sorting line with a Raspberry Pi, YOLOv8, a conveyor and a Dobot arm, built by a team of four.
- **[luanti-aibot](https://github.com/kris072008/luanti-aibot)**: a bot that plays a Minecraft-like game from an empty inventory to the Ender Dragon.
- **[rps-ai-booth](https://github.com/kris072008/rps-ai-booth)**: rock-paper-scissors against an AI that learns your patterns through a webcam.
- **[webots-cnn-colour-detection](https://github.com/kris072008/webots-cnn-colour-detection)**: an e-puck robot that searches for coloured blocks in Webots.

## Say hello

I'm looking for a **remote, part-time robotics or AI internship**. Message me on [LinkedIn](https://www.linkedin.com/in/krishna-mahajan-308066411).

If one of the tools is useful to you, a star helps other people find it. If something breaks, please open an issue in that project.
