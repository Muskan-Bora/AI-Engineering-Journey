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