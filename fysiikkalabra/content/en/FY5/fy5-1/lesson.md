# Moment: the turning effect of a force

> **Why** does a stuck wheel nut come loose with a long spanner, when the same force on a short spanner cannot make it budge?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: changing tyres in autumn in a home yard. A man kneels beside the rear wheel of a car and presses down with both hands on the end of a long breaker bar. The bar&#x27;s socket is on a wheel nut in the middle of the rim, and the bar reaches far to the left of the wheel. Behind him is a stack of winter tyres, and in front of him a short spanner lies on the asphalt. In the background are a red house and birches in yellow leaf." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-1-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea
A force can change the motion of a body, but it can also rotate the body. When a body is fixed to an axis, like a door on its hinges, a nut on a bolt or a seesaw on its support, it cannot move away but can only rotate about the axis. This axis is called the **axis of rotation**. The ability of a force to rotate a body about the axis of rotation is called the **turning effect**, and its size is measured by the **moment** (the moment of a force). The turning effect does not depend only on the size of the force. It also depends on the direction of the force and on the point of the body where the force acts.

### A door and the point of application of a force
A door is easy to open by pushing at the handle, which is far from the hinges. If the same force pushes close to the hinge, the door turns much less easily. If the door is pushed at its edge in the direction of the door towards the hinge, the door does not turn at all, even though the force is equally large. The three forces $\overline{F}_1$, $\overline{F}_2$ and $\overline{F}_3$ in the figure are therefore equally large, but their turning effects about the hinge are completely different.

<svg data-fig="ovi" viewBox="0 0 600 390" role="img" aria-label="A door seen from above. On the left is a wall and a hinge, from which the door extends to the right as a horizontal board. Three equally long red force arrows: F1 at the handle perpendicular to the door, F2 near the hinge, also perpendicular, and F3 at the end of the door along the door towards the hinge. Each force pushes the door, and the tip of the arrow touches the door. A dashed arc shows the direction in which the door opens. Schematic figure, not to scale." style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy51-ovi-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3dccb"/><stop offset="1" stop-color="#c9c2b2"/></linearGradient><linearGradient id="fy51-ovi-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1dfb5"/><stop offset="1" stop-color="#d9b26a"/></linearGradient></defs>
  <rect x="24" y="200" width="40" height="110" fill="url(#fy51-ovi-wall)" stroke="#1f2933" stroke-width="2"/>
  <line x1="26" y1="214" x2="62" y2="204" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="26" y1="234" x2="62" y2="224" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="26" y1="254" x2="62" y2="244" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="26" y1="274" x2="62" y2="264" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="26" y1="294" x2="62" y2="284" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt"/>
  <foreignObject x="15" y="167.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{wall}$</div></foreignObject>
  <path d="M484,250 A400,400 0 0 0 449.5,87.5" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-linejoin="round" stroke-dasharray="7 6"/>
  <rect x="84" y="242" width="400" height="16" rx="2" fill="url(#fy51-ovi-wood)" stroke="#a97a35" stroke-width="2.5"/>
  <line x1="84" y1="250" x2="490" y2="250" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="7 6"/>
  <circle cx="84" cy="250" r="11" fill="#6c757d" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="41" y="321.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{hinge}$</div></foreignObject>
  <line x1="84" y1="320" x2="84" y2="266" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="399" y="258" width="26" height="12" rx="3" fill="#6c757d" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="438" y="275.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{handle}$</div></foreignObject>
  <line x1="412" y1="362" x2="412" y2="287" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M412,270 L420,288 L404,288 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="350" y="331.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_1$</div></foreignObject>
  <line x1="150" y1="350" x2="150" y2="275" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M150,258 L158,276 L142,276 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="167" y="319.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_2$</div></foreignObject>
  <line x1="576" y1="250" x2="501" y2="250" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M484,250 L502,242 L502,258 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="507.5" y="207.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_3$</div></foreignObject>
  <foreignObject x="215" y="15.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{seen from above}$</div></foreignObject>
</svg>

### The lever arm of a force
The lever arm of a force is decided by the **line of action** of the force, the straight line that passes through the point of application of the force (in a spanner, the point where the hand grips) in the direction of the force. The **lever arm** $r$ of a force is the perpendicular distance from the axis of rotation to the line of action. When the force is perpendicular to the handle of the spanner, the lever arm equals the distance $d$ of the point of application from the axis. When the force is oblique, the lever arm is shorter than $d$. If the line of action passes through the axis of rotation, the lever arm is zero and the force does not rotate the body at all. This is why the force $\overline{F}_3$ along the door does not open the door.

<svg data-fig="varsi" viewBox="0 0 600 340" role="img" aria-label="A spanner around a nut. The axis of rotation O is at the centre of the nut. The handle of the spanner points horizontally to the right, and a hand pulls it at a point at the distance d from the axis. The force F points obliquely up and to the right, at an angle of 60 degrees to the extension of the handle. The line of action of the force is drawn dashed in both directions. The segment drawn from the axis perpendicular to the line of action is the lever arm r of the force, and it is shorter than d. Schematic figure." style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-1-varsi.webp" x="1.2" y="0" width="597" height="349.5" preserveAspectRatio="none"/>
  <foreignObject x="191" y="192" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r$</div></foreignObject>
  <foreignObject x="248" y="47.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$d$</div></foreignObject>
  <foreignObject x="461.5" y="20.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="442" y="87" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha$</div></foreignObject>
  <foreignObject x="68" y="155.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$O$</div></foreignObject>
  <foreignObject x="319" y="264.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{line of action}$</div></foreignObject>
</svg>

```pysahdy
A spanner is pulled obliquely to its handle. Is the lever arm then as long as the distance from the gripping point to the axis?
---
No. The lever arm is the perpendicular distance to the line of action, so for an oblique pull it is shorter than the distance to the gripping point.
```

## Formula: Moment of a force
The moment of a force about the axis of rotation is the product of the magnitude of the force and its lever arm:
```kaavat
moment of a force :: M = F r
```
where $M$ is the moment of the force ($\text{Nm}$), $F$ the magnitude of the force ($\text{N}$) and $r$ the lever arm of the force, that is the perpendicular distance from the axis of rotation to the line of action ($\text{m}$). The unit of moment is the newton metre $\text{Nm}$. It is not the same thing as the unit of energy, the joule, even though both are a product of a newton and a metre: in a moment the distance is perpendicular to the force, in work it is a displacement in the direction of the force.

```pysahdy
A force of $30\,\text{N}$ pulls perpendicular to a spanner handle at a distance of $0.40\,\text{m}$ from the centre of the nut. What is the moment of the force?
---
The force is perpendicular, so the lever arm is $0.40\,\text{m}$. The moment is $30\,\text{N}\cdot 0.40\,\text{m} = 12\,\text{Nm}$.
```

### Direction of rotation and sign
In addition to its magnitude, a moment has a direction of rotation. In this book a moment that rotates anticlockwise is positive and a moment that rotates clockwise is negative. When several forces act on a body, their moments are added together with their signs. The result is the **net moment**:
```latex
\Sigma M = M_1 + M_2 + M_3 + \ldots
```
where $\Sigma M$ is the net moment ($\text{Nm}$) and $M_1$, $M_2$, … are the moments of the individual forces about the same chosen axis of rotation ($\text{Nm}$). If the net moment on a body at rest that can rotate about a fixed axis is not zero, the body starts to rotate in the direction of the net moment. When a body stays at rest is studied more closely in the chapter *Equilibrium of a body: forces and moments*.

<svg data-fig="suunta" viewBox="0 0 600 320" role="img" aria-label="Two situations side by side. In both, a horizontal rod is fixed to the axis O at its left end. On the left, the force F acts on the right end of the rod upwards, and the curved arrow around the axis rotates anticlockwise: the moment is positive. On the right, the force acts on the end of the rod downwards, and the curved arrow rotates clockwise: the moment is negative." style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-1-suunta.webp" x="1.2" y="1.2" width="597" height="330.8" preserveAspectRatio="none"/>
  <foreignObject x="263.5" y="67.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="66" y="19.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{anticlockwise}$</div></foreignObject>
  <foreignObject x="66" y="275.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$M > 0$</div></foreignObject>
  <foreignObject x="34" y="185.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$O$</div></foreignObject>
  <foreignObject x="563.5" y="235.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="366" y="19.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{clockwise}$</div></foreignObject>
  <foreignObject x="366" y="275.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$M < 0$</div></foreignObject>
  <foreignObject x="334" y="185.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$O$</div></foreignObject>
</svg>

```pysahdy
The moments $+8\,\text{Nm}$ and $-5\,\text{Nm}$ act on a disc at rest that can rotate about its axis. Which way does the disc start to turn, and why?
---
The net moment is $+3\,\text{Nm}$. It is positive, so the disc starts to turn anticlockwise.
```

### The lever arm of an oblique force
Often the distance $d$ of the point of application from the axis of rotation is known, together with the angle $\alpha$ that the force makes with the line from the axis to the point of application (for example, the extension of the handle of the spanner). The axis, the point of application and the foot of the lever arm form a right-angled triangle whose hypotenuse is $d$. The lever arm is the side opposite the angle $\alpha$:
```latex
r = d\sin\alpha
```
where $r$ is the lever arm of the force ($\text{m}$), $d$ the distance of the point of application from the axis of rotation ($\text{m}$) and $\alpha$ the angle between the force and the extension of the handle. When $\alpha = 90^\circ$, $r = d$ and the moment is greatest. When $\alpha = 0^\circ$ or $\alpha = 180^\circ$, $r = 0$.

<svg data-fig="kulma" viewBox="0 0 600 340" role="img" aria-label="A right-angled triangle whose vertices are the axis of rotation O, the point of application of the force and the foot of the perpendicular drawn from the axis to the line of action. The hypotenuse is the distance d between the axis and the point of application. The side from the axis to the foot is the lever arm r of the force. The angle at the point of application is alpha, the same as the angle between the force and the extension of the arm. Therefore r is d times sine alpha." style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-1-kulma.webp" x="0" y="0" width="600" height="347.5" preserveAspectRatio="none"/>
  <foreignObject x="508" y="41" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="56" y="93.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$O$</div></foreignObject>
  <foreignObject x="247" y="67.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$d$</div></foreignObject>
  <foreignObject x="128" y="186.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r$</div></foreignObject>
  <foreignObject x="352" y="111.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha$</div></foreignObject>
  <foreignObject x="466.5" y="69.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha$</div></foreignObject>
  <foreignObject x="385" y="271.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r = d\sin\alpha$</div></foreignObject>
</svg>

## Worked example
A stuck nut is being loosened with a spanner. The hand grips the handle at a distance of $0.35\,\text{m}$ from the centre of the nut, which is the axis of rotation. The hand pulls the handle with a force of $240\,\text{N}$ that makes an angle of $65^\circ$ with the extension of the handle and turns the nut in the loosening direction. The nut comes loose only when the moment is at least $80\,\text{Nm}$. What is the moment of the hand's force about the axis of the nut, and does the nut come loose?

<!-- vaihe -->

**Given and find.** $F = 240\,\text{N}$, $d = 0.35\,\text{m}$, $\alpha = 65^\circ$ and the moment required by the nut $80\,\text{Nm}$. We are asked for the moment $M$ of the force and whether it is enough.

<!-- vaihe -->

**Principle.** The nut can only rotate about its axis, so the turning effect of the force is given by its moment $M = Fr$. The force is oblique to the handle, so the lever arm $r$ is shorter than the distance $d$: it is obtained from the right-angled triangle, $r = d\sin\alpha$.

<!-- vaihe -->

**Formula solved.** Substitute the expression for the lever arm into the formula for the moment:
```latex
\begin{aligned}
&M = F r \\
&M = F d\sin\alpha
\end{aligned}
```

<!-- vaihe -->

**Unit conversions.** Not needed: the force is in newtons and the distance in metres, so the moment comes in newton metres.

<!-- vaihe -->

**Substitution.** Substitute the numerical values with their units:
```latex
\begin{aligned}
M &= F d\sin\alpha \\
&= 240\,\text{N}\cdot 0.35\,\text{m}\cdot\sin 65^\circ \\
&\approx 76.1\,\text{Nm}
\end{aligned}
```

<!-- vaihe -->

**Result.** The moment of the force is $M \approx 76\,\text{Nm}$, to two significant figures like the distance $0.35\,\text{m}$. It is smaller than the $80\,\text{Nm}$ required by the nut, so the nut does not come loose.

<!-- vaihe -->

**Reasonableness.** If the same force acted perpendicular to the handle, the lever arm would be the whole $0.35\,\text{m}$ and the moment $240\,\text{N}\cdot 0.35\,\text{m} = 84\,\text{Nm}$. An oblique pull gives less, because $\sin 65^\circ \approx 0.91 < 1$. So the nut would come loose with the same force if the pull were perpendicular to the handle.

## Common misconception
The moment is not obtained by multiplying the force by the distance to the point of application, but by the distance to the line of action. The distance $d$ and the lever arm $r$ are equal only when the force is perpendicular to the line from the axis to the point of application. Another mistake is to think that a long spanner adds force. The force of the hand is the same, but with a long spanner its lever arm is longer, so the moment is greater. Loosening a nut does not require a certain force but a certain moment.

## Summary
- The turning effect of a force about an axis of rotation is measured by the moment $M = Fr$, whose unit is the newton metre $\text{Nm}$.
- The lever arm $r$ of a force is the perpendicular distance from the axis of rotation to the line of action of the force, not the distance to the point of application.
- The lever arm of an oblique force is $r = d\sin\alpha$. A force whose line of action passes through the axis does not rotate the body.
- By convention, a moment that rotates anticlockwise is positive and one that rotates clockwise is negative. The net moment is the sum of the moments with their signs.
- If the net moment on a body at rest that can rotate about an axis is not zero, the body starts to rotate.
