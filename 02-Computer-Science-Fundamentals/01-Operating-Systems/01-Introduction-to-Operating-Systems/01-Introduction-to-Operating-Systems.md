# ======================= #

# Module 1 – Introduction to Operating Systems

# ======================= #

## 1. Introduction to Operating Systems

### 1.1 What is an Operating System?

An **Operating System (OS)** is system software that acts as an interface between users, application programs, and computer hardware.

It manages the computer's hardware and software resources and provides an environment in which applications can execute.

In simple words, an Operating System helps us use computer hardware without needing to understand or manually control every hardware operation.

### 1.2 Common Examples of Operating Systems

Some commonly used Operating Systems are:

| Operating System | Where It Is Commonly Used |
|---|---|
| Windows | Desktop computers and laptops |
| macOS | Apple Mac computers |
| Linux | Servers, desktops, cloud infrastructure and embedded systems |
| Unix | Historical and modern enterprise computing systems |
| Android | Smartphones, tablets and other mobile devices |
| iOS | Apple iPhones |

**Important:** Unix is one of the historically significant operating systems. Linux is Unix-like, but Linux is not itself a Unix operating system.

### 1.3 Why Do We Need an Operating System?

A computer contains several hardware components, such as:

- CPU (Central Processing Unit)
- RAM (Random Access Memory)
- Hard Disk / SSD
- Keyboard
- Mouse
- Monitor
- Printer
- Network Interface (Wi-Fi / LAN)
- Touchscreen and other input devices

These components need coordination to work together.

Without an Operating System, application developers would have to handle many low-level hardware operations themselves.

The OS makes computer usage easier by managing these resources and providing standard services to applications.

---

# 2. What Does an Operating System Do?

An Operating System performs several important responsibilities.

The two major ideas to remember are:

1. **Resource Management**
2. **Convenience for Users and Application Developers**

## 2.1 OS as a Resource Manager

An Operating System acts as a **Resource Manager**.

A resource is something that a computer program or user needs to perform an operation.

The OS manages different hardware resources and provides software services that applications can use.

### A. Hardware Resources

Hardware resources are the physical components of a computer.

Examples:

| Hardware Resource | How the OS Manages It |
|---|---|
| CPU | Allocates CPU execution time to processes and threads |
| RAM | Allocates and manages memory for running programs |
| Hard Disk / SSD | Manages file storage and access |
| Keyboard | Handles keyboard input |
| Mouse | Handles mouse events |
| Monitor | Coordinates display output |
| Printer | Manages printing requests |
| Wi-Fi / LAN | Provides network communication facilities |

**Example:**

Imagine you are listening to music, downloading a file, and browsing the internet simultaneously.

All these activities need computer resources.

The Operating System coordinates CPU execution, memory usage, storage operations and network access so these applications can work together.

### B. Software Resources and Services

Applications also need services from the Operating System.

Examples include:

- Creating and managing processes.
- Opening, reading and writing files.
- Allocating memory.
- Communicating with hardware devices.
- Managing network communication.
- Enforcing access permissions.

The OS provides interfaces and services that allow software applications to request these operations.

**Important distinction:** Hardware components are physical resources. Software services are facilities provided by the OS to applications.

---

## 2.2 OS Provides Convenience to Users and Developers

One of the major purposes of an Operating System is to make computers easier to use.

It hides many low-level hardware details from application developers.

### Example: Printing Hello World

Consider a simple Python program:

```python
print("Hello World")
```

When we execute this program, the output appears on the screen.

As developers, we don't manually:

- Send electrical signals to the monitor.
- Control the display hardware.
- Manage the monitor's internal operations.
- Handle every low-level hardware instruction.

Instead, Python and its runtime provide a convenient printing interface, while the underlying operating system provides services for output and device interaction.

At a simplified level:

```text
Python Application
       |
       v
Python Runtime / Output Facilities
       |
       v
Operating System Services
       |
       v
Hardware / Display System
       |
       v
Output Appears on Screen
```

The exact implementation depends on the programming language, runtime, terminal and operating system.

**Key Takeaway:**

The Operating System hides much of the hardware complexity and provides standard services so developers can focus on application logic instead of controlling hardware directly.

---

# 3. Major Responsibilities of an Operating System

An Operating System performs several important functions.

## 3.1 Process Management

### What is Process Management?

Process Management is the responsibility of the OS to create, schedule, execute and manage processes.

A **process** is a program that is currently executing, together with its associated execution state and resources.

For example:

When you open Google Chrome, a running process is created. Depending on how the application works, it may create multiple processes.

When you open Task Manager in Windows, you can see different running processes.

### What does the OS manage?

- Process creation and termination.
- CPU allocation.
- Process scheduling.
- Communication between processes.
- Process synchronisation.
- Handling concurrency.
- Thread management.
- Deadlock handling.

### Example: Multiple Applications Running Together

Imagine you are simultaneously:

- Running VS Code.
- Listening to Spotify.
- Downloading a file.
- Browsing the internet.

All these applications need CPU time.

The Operating System manages which process or thread gets CPU execution time and when.

This is where **CPU Scheduling** becomes important.

### Important Topics Under Process Management

| Concept | Meaning |
|---|---|
| Scheduling | Deciding which process or thread gets CPU time |
| IPC | Inter-Process Communication; allows processes to exchange information |
| Synchronisation | Coordinates access to shared resources |
| Concurrency | Multiple tasks make progress during overlapping periods |
| Deadlocks | Processes become stuck waiting for resources held by one another |
| Threads | Smaller execution units within a process |

**Practical Connection:**

Windows Task Manager is a useful example of a tool that lets users observe processes and their resource consumption.

---

## 3.2 Memory / RAM Management

### What is Memory Management?

Memory Management is the responsibility of the OS to manage the computer's main memory (RAM).

Every running application needs memory to store instructions and data while it executes.

The OS manages how memory is allocated, used and released.

### What does the OS manage?

- Memory allocation.
- Memory deallocation.
- Tracking memory usage.
- Managing memory protection.
- Managing memory between multiple processes.
- Supporting virtual memory.

### Example

Imagine you open:

- VS Code.
- Google Chrome.
- Spotify.

All three applications require RAM.

The OS manages memory so that multiple applications can execute without freely overwriting one another's memory.

### Important Concepts

| Concept | Meaning |
|---|---|
| RAM | Main memory used by running programs |
| Memory Allocation | Assigning memory to a process |
| Memory Deallocation | Releasing memory that is no longer required |
| Paging | Dividing virtual memory into fixed-size pages and physical memory into frames |
| Segmentation | Dividing memory into logical variable-sized segments |
| Virtual Memory | A memory-management technique that provides processes with a virtual address space and can use secondary storage to support memory demands |

**Important:** Virtual Memory is one of the major topics in Operating Systems.

---

## 3.3 File System and Device Management

This responsibility can be understood in two parts.

### A. File System Management

A File System is the method used by an operating system to organise, store, retrieve and manage files on storage devices.

Examples of storage devices:

- HDD (Hard Disk Drive).
- SSD (Solid State Drive).
- Pen Drive.
- External Hard Disk.

### Example

When you create a folder named `Python Projects` on your computer and save a Python file inside it, the Operating System manages the file and directory operations.

It provides facilities to:

- Create files and folders.
- Read files.
- Write and modify files.
- Delete files.
- Organise directories.
- Manage file permissions.

### B. Device Management

The OS also coordinates communication with hardware devices through device drivers and other system components.

Examples:

- Printers.
- Keyboards.
- Mouse.
- Monitors.
- Network adapters.
- USB devices.

### Example

When you click Print in a document editor, the application requests a printing operation.

The OS coordinates the printing request and communicates with the printer through the appropriate software and device support.

**Important Concepts:**

- Device Drivers.
- Input / Output (I/O) Management.
- Device Interfaces.
- Storage Management.
- File System Implementation.

---

## 3.4 Protection and Security Mechanisms

### What is Protection and Security?

An Operating System provides mechanisms to protect computer resources, data and running processes from unauthorised access or misuse.

It helps ensure that users and applications can access only the resources they are permitted to use.

### What does the OS manage?

- User authentication.
- File permissions.
- Access control.
- Process isolation.
- Memory protection.
- Privileges and permissions.
- Security boundaries between applications.

### Example

Imagine your computer has two user accounts:

- Administrator.
- Standard User.

The administrator may have permission to install software and modify system settings, while a standard user may have restricted permissions.

The OS enforces these access rules.

Another example is process isolation: one application should not freely access another application's protected memory.

**Key Takeaway:**

Protection controls how resources are accessed. Security mechanisms help defend the system against unauthorised access and other threats.

---

# 4. Quick Revision – What Does an OS Do?

An Operating System is responsible for managing resources and providing services to users and applications.

Its major responsibilities include:

| Responsibility | Main Purpose |
|---|---|
| Process Management | Manages processes, threads and CPU scheduling |
| Memory Management | Manages RAM and virtual memory |
| File System Management | Organises and manages files and storage |
| Device Management | Coordinates communication with hardware devices |
| Protection and Security | Controls access and protects system resources |

### Remember This

**OS = Resource Manager + Service Provider + Interface between Applications and Hardware**

---

# 5. Interview Questions – Module 1

### Q1. What is an Operating System?

An Operating System is system software that acts as an interface between users, applications and hardware. It manages system resources and provides services required for application execution.

### Q2. Why do we need an Operating System?

We need an OS to manage hardware resources, coordinate application execution, provide common system services and make computer systems easier to use.

### Q3. Why is an OS called a Resource Manager?

Because it manages resources such as CPU, RAM, storage and I/O devices, and coordinates their allocation and usage among applications.

### Q4. What are the major responsibilities of an OS?

Process management, memory management, file system management, device management, protection and security.

### Q5. What is the difference between a program and a process?

A program is a set of instructions stored as a file. A process is an instance of a program that is currently executing.

### Q6. What is virtual memory?

Virtual memory is a memory-management technique that provides processes with virtual address spaces and allows the OS to manage memory beyond the immediately available physical RAM.

### Q7. What is process scheduling?

Process scheduling is the mechanism through which the OS selects which ready process or thread should receive CPU execution time.

---

# 6. My Learning Reflection

### Concepts I Understand

- What an Operating System is.
- Common examples of Operating Systems.
- OS as a Resource Manager.
- How an OS provides convenience to developers.
- Major responsibilities of an OS.

### Concepts I Need to Explore Further

- How CPU scheduling works internally.
- How memory allocation works.
- How virtual memory works.
- How device drivers communicate with hardware.
- How process isolation is implemented.

### Self-Assessment

Can I explain the following without looking at my notes?

- [ ] What is an Operating System?
- [ ] Why is an OS required?
- [ ] Why is an OS called a Resource Manager?
- [ ] How does an OS help application developers?
- [ ] What are the major responsibilities of an OS?

**Lecture Progress:**
- [x] Introduction to the Course
- [x] OS: What Does It Do?
- [ ] John von Neumann Architecture + History of Operating Systems

**Module 1 Status:** In Progress

**Last Updated:** 28 December 2026

# =============================

# John von Neumann Architecture + History of Operating Systems

**Module:** 1 – Introduction to Operating Systems  
**Course:** Operating Systems – Scaler  
**Status:** Completed  
**Date:** 29 December 2026

---

# PART 1 – John von Neumann Architecture

## 1. What is Computer Architecture?

Computer architecture explains how the major components of a computer system are organised and how they communicate to execute instructions.

The **John von Neumann Architecture** is a computer design model based on the stored-program concept.

Its key idea is:

> Instructions and data are stored in the same memory, and the CPU fetches instructions from memory, decodes them, and executes them.

This architecture forms the foundation of many general-purpose computers.

### Main components

1. Central Processing Unit (CPU)
2. Main Memory (RAM)
3. Input devices
4. Output devices
5. Communication buses

### Basic architecture diagram

```text
              +----------------------+
              |         CPU          |
              |                      |
              |  +------+  +------+  |
              |  |  CU  |  | ALU  |  |
              |  +------+  +------+  |
              |    Registers        |
              +----------+-----------+
                         |
                 System Bus
                         |
              +----------+-----------+
              |                      |
          +---+----+            +----+----+
          |  RAM   |            |   I/O   |
          |Memory  |            | Devices |
          +--------+            +---------+
```

## 2. What is the CPU?

**CPU (Central Processing Unit)** is the main processing component of a computer. It executes program instructions and performs calculations and logical operations.

The CPU consists of three important components:

### A. Control Unit (CU)

The Control Unit coordinates and controls the operations of the CPU.

Responsibilities:

- Fetches instructions from memory.
- Decodes instructions to understand what needs to be done.
- Sends control signals to other components.
- Coordinates data movement between CPU, memory and I/O devices.

**Example:** When a program asks the computer to add two numbers, the Control Unit coordinates the instruction execution and directs the ALU to perform the addition.

### B. Arithmetic Logic Unit (ALU)

The ALU performs arithmetic and logical operations.

**Arithmetic operations:**
- Addition
- Subtraction
- Multiplication
- Division

**Logical operations:**
- AND
- OR
- NOT
- Comparisons such as greater than, less than and equal to

**Example:**

```python
a = 10
b = 20
result = a + b
```

The CPU executes the addition operation using its arithmetic capabilities, typically through the ALU.

### C. Registers

Registers are very small, extremely fast storage locations inside the CPU.

They temporarily hold instructions, memory addresses, data and intermediate results required during instruction execution.

Registers are faster to access than RAM, but they have very limited storage capacity.

#### Important CPU registers

| Register | Full form | Purpose |
|---|---|---|
| PC | Program Counter | Stores the address of the next instruction to fetch. |
| MAR | Memory Address Register | Stores the memory address being accessed. |
| MDR | Memory Data Register | Holds data being transferred to or from memory. |
| CIR | Current Instruction Register | Holds the instruction currently being decoded or executed. |
| PSW | Program Status Word | Stores processor status information, including flags and execution-mode information. |

**Important distinction:**

- PC stores an instruction address.
- MAR stores the address for a memory access.
- MDR stores the actual data being transferred.
- CIR stores the instruction itself.

## 3. What is RAM?

**RAM (Random Access Memory)** is the computer's main memory. It temporarily stores programs and data that are currently being used by the system.

Characteristics:

- It is volatile memory: its contents are generally lost when power is removed.
- It provides fast access to active data and instructions.
- It is larger than CPU registers but slower to access.
- The CPU uses RAM to retrieve instructions and data required by running programs.

**Example:**

When you open VS Code, the operating system loads the required program components into memory so the CPU can execute them.

## 4. How are CPU and RAM interconnected?

The CPU and RAM communicate through buses.

A bus is a communication pathway used to transfer information between computer components.

Three commonly discussed bus types are:

| Bus | Purpose |
|---|---|
| Address Bus | Carries the address of the memory location being accessed. |
| Data Bus | Carries the actual data or instructions. |
| Control Bus | Carries control and coordination signals, such as read and write signals. |

**Example:** If the CPU needs data from a particular RAM location:

1. The CPU places the required memory address in the MAR.
2. The address is communicated to memory.
3. The CPU issues a memory-read control signal.
4. RAM provides the requested data.
5. The data is transferred through the data bus and received in the MDR.

---

# PART 2 – Instruction Cycle

## 5. What is the Instruction Cycle?

The instruction cycle is the sequence of steps followed by the CPU to execute a program instruction.

The three fundamental stages are:

1. Fetch
2. Decode
3. Execute

This cycle repeats as the CPU processes instructions.

### A. Fetch Stage

The CPU retrieves the next instruction from memory.

Steps:

1. The Program Counter (PC) contains the address of the next instruction.
2. The address is copied into the Memory Address Register (MAR).
3. The CPU sends a memory-read request.
4. The instruction is retrieved from RAM and transferred into the Memory Data Register (MDR).
5. The instruction is transferred to the Current Instruction Register (CIR).
6. The PC is updated to point to the next instruction.

**Purpose:** To bring the next instruction into the CPU.

### B. Decode Stage

The Control Unit examines the instruction stored in the CIR.

It determines:

- What operation needs to be performed.
- Which operands or data are required.
- Where the operands are located.
- Which CPU components must participate.

**Example:**

Suppose the instruction is conceptually:

```text
ADD R1, R2
```

The CPU decodes this instruction and understands that it needs to add the contents of registers R1 and R2.

### C. Execute Stage

The CPU performs the operation identified during decoding.

Depending on the instruction, execution may involve:

- Arithmetic or logical operations in the ALU.
- Moving data between registers.
- Reading or writing memory.
- Performing a branch or jump.
- Communicating with an I/O device.

**Example:**

```text
R1 = 10
R2 = 20

ADD R1, R2
```

The ALU performs the addition and the result is stored according to the instruction's destination.

### Instruction cycle summary

```text
       +-------------+
       |    FETCH    |
       | Get the     |
       | instruction |
       +------+------+
              |
              v
       +-------------+
       |   DECODE    |
       | Understand  |
       | instruction|
       +------+------+
              |
              v
       +-------------+
       |   EXECUTE   |
       | Perform the |
       | operation   |
       +------+------+
              |
              v
       Next instruction
```

**Interview point:** The CPU does not execute an entire program in one operation. It processes instructions through repeated instruction cycles. Modern processors may use pipelining, parallel execution and other optimisations, so actual execution can be more complex than this basic model.

---

# PART 3 – History of Operating Systems

## 6. Evolution of Operating Systems

Operating systems evolved as computer hardware, programming languages and user requirements became more advanced.

The four generations below are a simplified historical classification.

### First Generation (Approximately 1940s–1950s)

**No general-purpose operating systems.**

Characteristics:

- Computers used vacuum tubes.
- Programming was done using machine language.
- Programs were entered manually.
- Users directly interacted with computer hardware.
- Only one job was generally handled at a time.

**Limitation:** Operating computers required significant manual effort, and hardware resources were not used efficiently.

### Second Generation (Approximately 1950s–1960s)

**Batch Operating Systems emerged.**

Characteristics:

- Transistors replaced vacuum tubes.
- Assembly language and early high-level languages became more common.
- Similar jobs were grouped into batches.
- Jobs were processed one after another without requiring continuous manual intervention.

**Example:** A group of payroll jobs could be submitted together and processed as a batch.

**Limitation:** Users generally had to wait until their batch was processed to receive results.

### Third Generation (Approximately 1960s–1980s)

**Multiprogramming and time-sharing systems developed.**

Characteristics:

- Integrated circuits improved computer performance.
- Multiple programs could reside in memory.
- The CPU could switch between jobs.
- Time-sharing allowed multiple users to interact with a computer system.
- Operating systems became more sophisticated.

Important historical development:

**UNIX** was developed at Bell Labs in 1969. It became highly influential in the development of modern operating systems.

### Fourth Generation (Approximately 1980s–Present)

**Personal computers, graphical interfaces and networked systems expanded.**

Characteristics:

- Microprocessors became widely available.
- Personal computers became popular.
- Graphical User Interfaces (GUIs) became mainstream.
- Networking and internet connectivity developed.
- Distributed computing and mobile operating systems became important.

Examples:

- Microsoft Windows
- macOS
- Linux distributions
- Android
- iOS

**Key takeaway:** Operating systems evolved from manually operated computing environments into sophisticated systems that manage multiple processes, memory, storage, devices, security and networking.

---

# PART 4 – Uni-programming and Multiprogramming

## 7. What is Uni-programming?

Uni-programming is a system in which only one user program is resident for execution at a time.

If that program waits for an I/O operation, the CPU may remain idle until the operation completes.

**Example:**

Imagine a program that reads data from a disk.

While waiting for the disk operation, the CPU may have no other user program to execute.

**Limitation:** CPU utilisation can be inefficient because the CPU may remain idle during I/O waits.

## 8. What is Multiprogramming?

Multiprogramming is an operating system technique in which multiple programs are kept in main memory at the same time.

When one program waits for an I/O operation, the operating system can schedule another ready program to use the CPU.

**Example:**

Suppose three programs are loaded into memory:

- Program A: Waiting for disk input.
- Program B: Ready to execute.
- Program C: Ready to execute.

If Program A waits for disk input, the CPU can execute Program B instead of remaining idle.

**Main objective:** Improve CPU utilisation by reducing idle time.

### Uni-programming vs Multiprogramming

| Uni-programming | Multiprogramming |
|---|---|
| One user program at a time. | Multiple programs can reside in memory. |
| CPU may remain idle during I/O waits. | CPU can switch to another ready program. |
| Lower CPU utilisation in many workloads. | Better CPU utilisation. |
| Simpler execution environment. | Requires more complex memory and scheduling management. |

## 9. Multiprogramming vs Multitasking

These concepts are related, but they emphasise different things.

### Multiprogramming

- Multiple programs are kept in memory.
- When one program waits, another can use the CPU.
- The primary objective is improving CPU utilisation.

### Multitasking

- The operating system allows multiple tasks to make progress seemingly at the same time.
- The CPU rapidly switches between tasks through scheduling and context switching.
- The primary objective is responsive execution and the ability to work with multiple tasks.

**Example:**

You are using your laptop and:

- Listening to music.
- Browsing the internet.
- Editing code in VS Code.
- Downloading a file.

The operating system manages these activities so they can make progress without you manually switching between programs.

**Important:** On a single CPU core, tasks generally take turns executing. On multicore processors, multiple tasks can also execute simultaneously on different cores.

### Comparison

| Multiprogramming | Multitasking |
|---|---|
| Focuses on CPU utilisation. | Focuses on running multiple tasks responsively. |
| Multiple programs reside in memory. | Multiple tasks are scheduled to make progress. |
| Often associated with switching when a job waits. | Commonly uses time-sharing and scheduling. |

---

# PART 5 – Types and Classifications

## 10. Single-user vs Multi-user Operating Systems

This is a classification based on how many users a system supports.

### Single-user Operating System

Designed primarily for one user to use the system at a time.

Examples include traditional personal-computer environments.

### Multi-user Operating System

Allows multiple users to access the same computer system and share its resources.

Examples:

- UNIX
- Linux server environments

**Example:** Multiple developers can connect to the same Linux server using separate user accounts and work simultaneously.

**Important:** Single-user/multi-user is a user-support classification. It is not a direct classification of multiprogramming itself.

## 11. Preemptive vs Non-preemptive Scheduling

This distinction describes how the operating system manages CPU allocation.

### A. Preemptive Scheduling

The operating system can interrupt a running process and allocate the CPU to another process.

**Example:**

Suppose Process A is executing. Its allocated time slice expires, so the scheduler can pause A and give the CPU to Process B.

Advantages:

- Better responsiveness.
- Fairer CPU sharing in many workloads.
- Important for interactive systems.

### B. Non-preemptive Scheduling

Once a process receives the CPU, it continues executing until it finishes, blocks, or voluntarily gives up the CPU.

**Example:**

A process performs its work and releases the CPU before another process gets a turn.

Advantages:

- Simpler scheduling behaviour.
- Less forced interruption.

Disadvantage:

- A long-running process can make other processes wait.

**Interview point:** Preemption means the operating system can take the CPU away from a running process. It does not mean the process is terminated.

---

# PART 6 – Command Line and Graphical User Interfaces

## 12. Types of User Interfaces

Users interact with operating systems through different interfaces.

Two common types are CLI and GUI.

### A. CLI – Command Line Interface

CLI allows users to interact with the computer by entering text commands.

Examples:

- Windows Command Prompt
- PowerShell
- Linux Terminal
- macOS Terminal

Example:

```bash
mkdir my_project
cd my_project
```

The user creates a directory and navigates into it using commands.

Advantages:

- Efficient for automation.
- Useful for server administration.
- Supports scripting.
- Often consumes fewer graphical resources.

### B. GUI – Graphical User Interface

GUI allows users to interact with a computer through visual elements.

Examples:

- Windows desktop
- macOS desktop
- Linux desktop environments

Common elements:

- Windows
- Icons
- Menus
- Buttons
- Mouse pointers

Advantages:

- Easier for many users to learn.
- Visual interaction.
- Convenient for everyday desktop tasks.

### CLI vs GUI

| CLI | GUI |
|---|---|
| Text-based interaction. | Graphical interaction. |
| Commands are entered manually or through scripts. | Uses windows, icons, menus and pointers. |
| Powerful for automation. | Convenient for visual tasks. |
| Requires command knowledge. | Often easier for beginners. |

**Important correction:** Windows, macOS and Linux can support both CLI and GUI environments. They are not exclusively text-based or graphical operating systems.

For example, macOS has a graphical desktop and a Terminal application.

---

# PART 7 – CPU Execution Modes

## 13. What are CPU Execution Modes?

Modern operating systems need to protect the system from applications that could accidentally or intentionally damage important resources.

To achieve this, processors provide different execution privilege levels.

Two commonly discussed modes are:

1. User Mode
2. Kernel Mode

### A. User Mode

User mode is the restricted execution mode in which ordinary applications run.

Examples:

- Web browsers
- VS Code
- Music players
- Python programs
- Games

Characteristics:

- Applications have restricted access to hardware and protected resources.
- They cannot directly execute privileged CPU instructions.
- They cannot freely access protected kernel memory.
- They request operating system services through controlled mechanisms.

**Example:**

When your Python application needs to read a file, it uses an operating-system-supported API. The operating system handles the protected operations required to access the file.

### B. Kernel Mode

Kernel mode is the privileged execution mode used by the operating system kernel and other suitably privileged components.

Characteristics:

- Allows execution of privileged CPU instructions.
- Provides access to protected kernel memory.
- Manages hardware and system resources.
- Handles process scheduling, memory management and device operations.

**Example:**

When an application requests a file read, the operating system's kernel performs the necessary protected operations to interact with the storage subsystem.

### User Mode vs Kernel Mode

| User Mode | Kernel Mode |
|---|---|
| Restricted privileges. | Elevated privileges. |
| Used by ordinary applications. | Used by the operating system kernel and privileged components. |
| Cannot execute privileged instructions. | Can execute privileged instructions. |
| Access to protected memory is restricted. | Can access protected kernel memory. |
| Application errors are generally isolated. | Kernel errors can affect the entire system. |

## 14. What is a Mode Bit?

A mode bit is a simplified teaching concept used to represent the processor's current execution privilege.

In a basic model:

- `0` = Kernel Mode
- `1` = User Mode

The exact encoding is processor-architecture dependent. The important idea is that the CPU maintains privilege state and enforces restrictions based on it.

The operating system and processor use this privilege information to prevent ordinary applications from performing restricted operations.

### Role of PSW

**PSW – Program Status Word** is a processor status register or status structure.

It can contain information such as:

- Condition flags.
- Processor status.
- Interrupt-related state.
- Execution privilege or mode information, depending on the architecture.

The mode bit is often introduced as part of the PSW in basic operating-system explanations.

**Remember:** Modern processors may use more complex privilege-level mechanisms rather than one simple mode bit.

## 15. How does a system switch from User Mode to Kernel Mode?

Applications sometimes need services that require privileged operations.

The operating system provides controlled entry points, such as system calls.

**Example: Reading a file**

1. A Python application requests a file operation.
2. The application calls a library or operating-system API.
3. A system call transfers control to the operating system.
4. The processor enters an appropriate privileged execution level.
5. The kernel performs the requested operation.
6. The result is returned to the application.
7. Execution resumes in user mode.

This controlled transition is important for security and system stability.

**Important terminology:**

- A system call is a controlled request for an operating-system service.
- A mode switch changes the processor's execution privilege.
- A context switch changes which process or thread is executing.

These are different operations, even though they can occur together in some situations.

---

# PART 8 – Process Creation: fork() and spawn()

## 16. What is a Process?

A process is a program that is currently being executed.

A program is a passive file stored on disk, whereas a process is an executing instance of that program.

Example:

- `python.py` stored on your computer is a program.
- Running `python python.py` creates a process.

The operating system manages processes and their resources.

## 17. What is fork()?

`fork()` is a process-creation system call available in Unix-like operating systems, including Linux and macOS.

It creates a new process by duplicating the calling process.

The original process is called the **parent process**, and the newly created process is called the **child process**.

### How fork() works

1. A process calls `fork()`.
2. The operating system creates a child process.
3. The child initially has a process state based on the parent.
4. Both processes continue execution from the point after the `fork()` call.
5. The return value helps distinguish the parent and child.

### Return values of fork()

- In the parent process: returns the child's process ID.
- In the child process: returns `0`.
- On failure: returns `-1` in the parent.

### Example (C)

```c
#include <stdio.h>
#include <unistd.h>

int main() {
    int pid = fork();

    if (pid == 0) {
        printf("Child Process\n");
    } else if (pid > 0) {
        printf("Parent Process\n");
    } else {
        printf("Fork Failed\n");
    }

    return 0;
}
```

The parent and child are separate processes. Their execution order is not guaranteed, so the output order can vary.

**Important:** Modern operating systems commonly use copy-on-write techniques. This means the child does not necessarily receive an immediate full physical copy of all the parent's memory.

## 18. What is spawn()?

Spawn refers to a family of process-creation mechanisms that start a new process.

For example, Windows provides the `CreateProcess()` API to create a new process.

On POSIX systems, functions such as `posix_spawn()` are also available.

### fork() vs spawn()

| fork() | Spawn |
|---|---|
| Creates a child process based on the calling process. | Starts a new process using a specified program or process-creation mechanism. |
| Commonly used in Unix-like systems. | Process-spawning mechanisms exist across operating systems. |
| Parent and child initially have related process state. | The new process is started to execute the requested program. |
| Commonly used before `exec()` in Unix process creation. | Often provides a more direct process-launching approach. |

### Operating system differences

- Linux and macOS support `fork()`.
- Windows does not provide the POSIX `fork()` system call as its normal process-creation interface.
- Windows commonly uses `CreateProcess()`.
- Python's multiprocessing module uses different process-start methods depending on the platform and configuration. On Windows, `spawn` is the standard method.

**Important correction:** Do not assume that every Windows process is created by a function literally named `spawn()`. `CreateProcess()` is the main Windows API to know.

---

# PART 9 – Quick Revision

## 19. Important Concepts at a Glance

| Concept | Remember |
|---|---|
| Von Neumann Architecture | Instructions and data share the same memory. |
| CPU | Executes program instructions. |
| CU | Controls and coordinates CPU operations. |
| ALU | Performs arithmetic and logical operations. |
| Registers | Small, fast storage locations inside the CPU. |
| PC | Holds the next instruction address. |
| MAR | Holds the memory address being accessed. |
| MDR | Holds data being transferred. |
| CIR | Holds the current instruction. |
| RAM | Volatile main memory. |
| Fetch | Retrieves an instruction. |
| Decode | Understands the instruction. |
| Execute | Performs the operation. |
| Multiprogramming | Multiple programs reside in memory. |
| Multitasking | Multiple tasks make progress through scheduling. |
| Preemptive scheduling | OS can interrupt a running process. |
| User Mode | Restricted execution privileges. |
| Kernel Mode | Privileged execution. |
| System Call | Controlled request for an OS service. |
| fork() | Creates a child process in Unix-like systems. |
| CreateProcess() | Windows process-creation API. |

## 20. Interview Questions for Module 1

1. What is an operating system, and why is it required?
2. Explain the John von Neumann Architecture.
3. What is the difference between CU and ALU?
4. What are CPU registers? Explain PC, MAR, MDR and CIR.
5. Explain the fetch-decode-execute cycle.
6. What is the difference between RAM and CPU registers?
7. Explain the four generations of operating systems.
8. What is the difference between uni-programming and multiprogramming?
9. Differentiate between multiprogramming and multitasking.
10. What is the difference between preemptive and non-preemptive scheduling?
11. Differentiate between CLI and GUI.
12. Explain user mode and kernel mode.
13. What is a mode bit, and what is its relationship with PSW?
14. What is a system call?
15. Explain the difference between fork() and spawn-based process creation.

---

# Learning Progress

**Module 1 – Introduction to Operating Systems: COMPLETED**

- [x] Lecture 1 – Introduction to the Course
- [x] Lecture 2 – OS: What Does It Do?
- [x] Lecture 3 – John von Neumann Architecture + History of Operating Systems
- [x] Lecture 4 – Modes of CPU Execution + FORK()


**Revision status:** Pending – to be completed after studying the module.

**My learning takeaway:**

I learned how a computer executes instructions through the CPU, how RAM and registers support execution, how operating systems evolved, and how the OS manages multiple programs and protects the system using execution modes and controlled process operations.

**Next step:** Begin Module 2 after revising Module 1.

---

*Reference textbook: Modern Operating Systems, 4th Edition – Andrew S. Tanenbaum and Herbert Bos. Use it as a supporting reference for concepts that need deeper understanding.*

# ============================================================