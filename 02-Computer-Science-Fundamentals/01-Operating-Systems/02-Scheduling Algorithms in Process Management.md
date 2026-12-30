# Process Management – Introduction to Processes

**Module:** 2 – Scheduling Algorithms in Process Management 
**Topic:** What is a Process?  
**Status:** Lecture Completed  
**Date:** 30 December 2026

---

# PART 1 – Program vs Process

## 1. What is a Program?

A **program** is a set of instructions written to perform a specific task.

It is a passive entity stored in secondary storage, such as an HDD or SSD, until it is executed.

**Examples:**
- Google Chrome installed on your computer.
- A Python file such as `calculator.py`.
- A music player application.
- A text editor.

Example:

```python
# calculator.py

a = 10
b = 20

result = a + b

print(result)
```

This Python file is a program. It contains instructions, but it is not necessarily executing.

## 2. What is a Process?

A **process is a program in execution.**

When a program is executed, the operating system creates a process and provides it with the resources and execution environment required to run.

These resources and associated information may include:

- Memory address space.
- CPU execution time.
- CPU register state.
- Threads.
- Open files.
- I/O resources.
- Other operating-system-managed resources.

A process is considered an active entity because it is executing or waiting to execute.

**Example:**

When you open Google Chrome:

1. Chrome's program files are stored on your disk.
2. You launch Chrome.
3. The operating system creates one or more processes.
4. Memory and other required resources are made available.
5. The CPU executes instructions belonging to those processes.

### Important characteristics

- A program is passive; a process is active.
- A program is stored as an executable or source file.
- A process is an executing instance of a program.
- A single program can create multiple processes.
- Each process has its own process identity and execution context.

**Example:**

You can open the same Python script multiple times. Depending on how you launch it, the operating system can create multiple independent process instances executing the same program.

### Program vs Process

| Program | Process |
|---|---|
| Passive entity. | Active entity. |
| Stored on secondary storage. | Has an execution environment managed by the OS. |
| Contains instructions. | Executes instructions. |
| Does not need an allocated execution context. | Requires resources and execution state. |
| One program can be executed multiple times. | Each execution instance is a process. |

---

# PART 2 – Memory Organisation of a Process

## 3. How does a Process use RAM?

When a program executes, the operating system provides it with a virtual address space.

The process's memory is logically organised into different regions.

A simplified process memory layout contains:

1. Text / Code Segment
2. Data Segment
3. Heap
4. Stack

**Important:** This is a simplified conceptual layout. Actual layouts depend on the operating system, compiler, executable format and runtime environment.

### Simplified Memory Layout

```text
       Process Virtual Address Space
       +---------------------------+
       |                           |
       |          STACK            |
       |   Function calls          |
       |   Local variables         |
       |   Return addresses        |
       |            |              |
       |            v              |
       |                           |
       |           ...             |
       |                           |
       |            ^              |
       |            |              |
       |           HEAP            |
       |   Dynamic memory          |
       |   allocation              |
       |                           |
       +---------------------------+
       |       DATA SEGMENT        |
       |   Global variables        |
       |   Static variables        |
       +---------------------------+
       |       TEXT SEGMENT        |
       |   Program instructions    |
       +---------------------------+
```

The stack and heap are commonly shown growing towards each other in a simplified diagram. Actual memory layouts can differ.

## 4. Text / Code Segment

The text segment contains the executable machine instructions of a program.

For example:

```python
def calculate():
    a = 10
    b = 20
    return a + b
```

The compiled instructions corresponding to the program's code are represented in its code segment.

Characteristics:

- Contains executable instructions.
- Commonly protected against ordinary writes.
- May be shared between processes executing the same program, depending on the system.

**Remember:** The CPU fetches and executes instructions belonging to this code.

## 5. Data Segment

The data segment stores global and static variables.

It is commonly divided into:

### A. Initialised Data Segment

Contains global and static variables that have an explicitly assigned initial value.

Example in C:

```c
int count = 10;
static int total = 100;
```

### B. Uninitialised Data Segment (BSS)

Contains global and static variables that are uninitialised or implicitly initialised to zero.

Example:

```c
int count;
static int total;
```

**Important correction:** Static data is not the same as stack space. Global and static variables generally belong to the data/BSS regions, not the runtime stack.

## 6. Heap Segment

The heap is a memory region used for dynamic memory allocation.

Memory is requested during program execution rather than being determined entirely at compile time.

In C, common dynamic allocation functions include:

- `malloc()`
- `calloc()`
- `realloc()`
- `free()`

Example:

```c
#include <stdlib.h>

int main() {
    int *arr;

    arr = (int *)malloc(5 * sizeof(int));

    free(arr);

    return 0;
}
```

Explanation:

1. `malloc()` requests memory dynamically.
2. The returned pointer refers to the allocated memory if successful.
3. The program uses that memory.
4. `free()` releases the allocation.

**Characteristics:**

- Used for dynamic memory allocation.
- Memory can remain allocated beyond the lifetime of an individual function call.
- Allocation and deallocation are managed by the program and/or runtime allocator.
- Incorrect management can cause memory leaks or invalid memory access.

## 7. Stack Segment (Runtime Stack)

The stack stores information required for function execution.

It commonly contains:

- Function call frames.
- Local variables with automatic storage duration.
- Function parameters in some calling conventions.
- Return addresses.
- Saved registers and other execution information.

Example:

```c
void calculate() {
    int a = 10;
    int b = 20;
}

int main() {
    calculate();
    return 0;
}
```

When `calculate()` is called:

1. A function call frame is created on the stack.
2. Information required for executing the function is stored.
3. The function executes.
4. When it returns, its call frame is normally removed.

### What happens during recursion?

Recursion occurs when a function calls itself.

Each active function call normally requires its own call frame.

Example:

```python
def countdown(n):
    if n == 0:
        return

    print(n)
    countdown(n - 1)

countdown(3)
```

Conceptually, the stack contains frames for:

```text
countdown(3)
countdown(2)
countdown(1)
countdown(0)
```

As each call returns, its frame is removed.

**Important:** Deep recursion can consume too much stack space and result in a stack overflow or recursion-related error.

### Stack vs Heap

| Stack | Heap |
|---|---|
| Used for function call frames and automatic local storage. | Used for dynamic memory allocation. |
| Allocation and release commonly follow function-call lifetimes. | Allocation lifetime is controlled by the allocator/runtime and program. |
| Usually managed automatically. | Management depends on the language and runtime. |
| Often relatively limited in size. | Often supports larger allocations. |

**Python connection:** Python objects are commonly allocated in a managed heap. Python function calls also use execution frames, but you should not assume that every Python local variable is stored on a traditional native stack exactly like a C local variable.

---

# PART 3 – High-Level Operations of a Process

## 8. Process Lifecycle

A process does not simply start and finish. During its lifetime, it moves through different states depending on CPU availability, I/O operations and operating-system decisions.

Common process operations include:

1. Creation
2. Scheduling and Execution
3. Blocking / Waiting
4. Suspension
5. Resumption
6. Termination

Let's understand each one.

## 9. Process Creation

When a process is created, the operating system establishes the required execution environment.

The OS typically:

- Assigns a Process ID (PID).
- Creates a Process Control Block (PCB).
- Sets up the process's address space.
- Initialises execution information.
- Establishes required resource and security information.
- Makes the process eligible for scheduling.

**Example:**

When you execute:

```bash
python calculator.py
```

The operating system creates a process to execute the Python interpreter and run the requested script.

**Important:** A process does not receive exclusive ownership of the CPU. It receives CPU execution time through scheduling.

## 10. Process Scheduling and Execution

The CPU can execute only a limited number of instruction streams simultaneously, depending on the number of available cores and hardware capabilities.

The operating system uses a scheduler to decide which ready process should receive CPU time.

Example:

```text
Process A – Ready
Process B – Running
Process C – Ready
```

The scheduler may select Process A next, depending on the scheduling algorithm and priorities.

The CPU then executes the selected process.

## 11. Process Blocking / Waiting

A process becomes blocked when it cannot continue execution until some event occurs.

Common reasons:

- Waiting for disk I/O.
- Waiting for keyboard input.
- Waiting for network data.
- Waiting for a resource.
- Waiting for an event or synchronisation condition.

**Example:**

Suppose a process requests data from a disk.

1. The process makes an I/O request.
2. The required data is not immediately available.
3. The process enters a waiting/blocked state.
4. The scheduler selects another ready process.
5. When the I/O operation completes, the waiting process can become ready again.

### Does every system call block a process?

No.

A system call is a request to the operating system. Some system calls complete quickly without blocking, while others may cause a process to wait.

**Important correction regarding fork():**

Calling `fork()` does not automatically block the parent process. It creates a child process. The parent and child can both become eligible for execution. The parent blocks only if it performs an operation such as `wait()` and has to wait for the child.

## 12. Process Suspension

Suspension means the operating system temporarily stops a process from being eligible for execution.

In some systems, suspension can involve moving a process's memory contents or selected memory pages from RAM to secondary storage.

This is associated with swapping and memory management.

Reasons for suspension can include:

- Memory pressure.
- Administrative actions.
- Resource management.
- System or job-control decisions.

**Example:**

A process may be suspended by the operating system or an administrator and remain unable to execute until it is resumed.

**Important distinction:**

Blocking and suspension are not the same.

- Blocking: The process is waiting for an event or resource.
- Suspension: The process has been deliberately stopped from execution.

A process can be both blocked and suspended.

## 13. Process Resumption

Resumption means allowing a suspended process to continue participating in execution.

Depending on its state:

- A suspended ready process may return to the ready state.
- A suspended blocked process may return to a blocked state and later become ready when its event completes.

The scheduler can select the process when it becomes ready.

## 14. Process Termination

A process terminates when it finishes execution or is stopped by an external condition.

Possible reasons:

- Normal program completion.
- An error or exception.
- An explicit termination request.
- Being terminated by another authorised process or the operating system.

During termination, the operating system reclaims resources associated with the process.

Examples:

- Releasing memory mappings.
- Closing or cleaning up file resources.
- Releasing process-related kernel resources.
- Updating process-management information.

**Important:** Some operating systems retain limited process information temporarily after termination, such as a Unix zombie process, until the parent collects its exit status.

### Simplified Process State Diagram

```text
             +---------+
             |   NEW   |
             +----+----+
                  |
                  v
             +---------+
        +--->|  READY  |<-------------+
        |    +----+----+              |
        |         |                   |
        |      Dispatch               |
        |         |                   |
        |         v                   |
        |    +---------+              |
        |    | RUNNING |              |
        |    +----+----+              |
        |         |                   |
        |   I/O / Event wait          |
        |         |                   |
        |         v                   |
        |    +---------+              |
        +----| BLOCKED |--------------+
          Event completed

             RUNNING
                |
                v
           TERMINATED
```

This is a simplified five-state process model. Suspension adds additional states such as Ready Suspended and Blocked Suspended in more detailed models.

---

# PART 4 – Process Attributes

## 15. What are Process Attributes?

Every process has information associated with it that the operating system uses to identify, manage, schedule and protect it.

These details are known as process attributes or process metadata.

The exact fields and implementation can differ between operating systems.

### 1. Process Identification Attributes

These uniquely identify a process and its relationships.

Examples:

- PID (Process ID): Unique process identifier within the relevant process namespace.
- PPID (Parent Process ID): Identifier of the parent process.
- User ID: Identifies the user associated with the process.
- Group ID: Identifies the associated user group.

Example:

```bash
ps -ef
```

This Linux command displays information about running processes, including their PIDs and parent PIDs.

### 2. CPU-Related Attributes

These describe the process's CPU execution information.

Examples:

- Program Counter (PC): Address of the next instruction to execute.
- General Purpose Registers (GPRs): Registers used to store operands and intermediate values.
- CPU status information.
- Scheduling priority.
- CPU scheduling state.

**What is GPR?**

GPR stands for General Purpose Register.

These registers hold values required during program execution, such as numbers, addresses and intermediate calculation results.

**What is process priority?**

Priority helps the scheduler determine which process should receive CPU time.

A higher-priority process may be scheduled ahead of a lower-priority process, depending on the scheduling policy.

### 3. Memory-Related Attributes

These describe the memory associated with a process.

Examples:

- Memory limits.
- Virtual memory information.
- Page tables or references to memory-management structures.
- Memory mappings.
- Stack and heap information.

**What is a Page Table?**

A page table is a data structure used by the memory-management system to map virtual addresses to physical memory addresses.

It helps the operating system and processor manage virtual memory.

### 4. File-Related Attributes

These describe files and file-related resources used by a process.

Examples:

- Open file descriptors.
- File access information.
- References to file objects.
- Current working directory.

Example:

A Python process may have files open for reading and writing.

### 5. I/O-Related Attributes

These describe the I/O resources associated with a process.

Examples:

- Open device handles.
- Pending I/O operations.
- I/O status.
- Input and output resource information.

Example:

A process may be waiting for keyboard input or reading information from a disk.

### 6. Protection and Security Attributes

These describe what a process is allowed to access and execute.

Examples:

- User and group permissions.
- Privilege information.
- Access-control information.
- Security context.
- Execution privilege level.

These attributes help prevent unauthorised access to system resources.

---

# PART 5 – Process Control Block (PCB)

## 16. What is a Process Control Block?

**PCB (Process Control Block)** is an important operating-system data structure that stores the information required to manage a process.

Every process has an associated PCB or equivalent process-management structure maintained by the operating system.

It contains the process's execution context and management information.

You can think of the PCB as the operating system's record of a process.

### Information stored in a PCB

| PCB field | Information |
|---|---|
| Process ID | Unique process identifier. |
| Process State | New, Ready, Running, Blocked, etc. |
| Program Counter | Address of the next instruction. |
| CPU Registers | Saved register values. |
| Scheduling Information | Priority and scheduling-related data. |
| Memory Information | Address-space and memory-management information. |
| I/O Information | I/O status and associated resources. |
| File Information | Open-file references and related details. |
| Accounting Information | Resource usage and process statistics. |
| Security Information | Credentials and access-related information. |

### Why is PCB important?

The PCB allows the operating system to track and manage multiple processes.

For example, when a process stops executing temporarily, the OS needs to preserve its execution information so it can continue later.

This information is stored in the process's execution context, represented by PCB and associated structures.

## 17. PCB and Context Switching

A context switch occurs when the CPU stops executing one process or thread and switches to another.

The operating system must preserve the execution state of the outgoing task and restore the execution state of the incoming task.

Simplified steps:

1. Process A is currently running.
2. An interrupt, scheduling event or other condition causes a switch.
3. The OS saves the relevant CPU execution state of Process A.
4. The OS selects Process B.
5. The saved execution state of Process B is restored.
6. The CPU resumes execution of Process B.

### Example

Imagine you are:

- Writing code in VS Code.
- Listening to music.
- Downloading a file.

The operating system schedules the processes and threads involved in these activities.

When the CPU switches between execution contexts, it must preserve the state required for each task to continue correctly.

**Important:** A context switch has overhead because the CPU and operating system must save and restore execution state.

### PCB as a Process Context

The PCB is sometimes described as the process's context or environment in introductory OS courses.

More precisely, the PCB stores important process-management information, including references to or representations of the execution context. Modern operating systems may distribute this information across several kernel data structures.

---

# PART 6 – Quick Revision

## 18. Important Concepts at a Glance

| Concept | Remember |
|---|---|
| Program | Passive set of instructions. |
| Process | Program in execution. |
| Main Memory | RAM. |
| Secondary Storage | HDD, SSD, USB drive, etc. |
| Text Segment | Executable program instructions. |
| Data Segment | Global and static variables. |
| Heap | Dynamic memory allocation. |
| Stack | Function calls and automatic local storage. |
| PID | Process identifier. |
| PC | Next instruction address. |
| GPR | General Purpose Registers. |
| Page Table | Maps virtual memory addresses to physical memory. |
| PCB | Process-management data structure. |
| Context Switch | Switching CPU execution between processes or threads. |
| Blocking | Waiting for an event or resource. |
| Suspension | Temporarily preventing a process from executing. |
| Termination | Ending process execution and cleaning up resources. |

---

# PART 7 – Interview Preparation

## 19. Important Interview Questions

1. What is a process?
2. What is the difference between a program and a process?
3. Can one program create multiple processes? Explain with an example.
4. What happens when a program is executed?
5. Explain the memory layout of a process.
6. What is the difference between the stack and heap?
7. What is the difference between the data segment and stack segment?
8. What is dynamic memory allocation?
9. What are the different operations in a process lifecycle?
10. What is the difference between a blocked process and a suspended process?
11. What happens when a process is terminated?
12. What are process attributes?
13. What is a Process Control Block?
14. What information is stored inside a PCB?
15. Why is PCB important during context switching?
16. What is a context switch, and why does it have overhead?
17. What are General Purpose Registers?
18. What is the role of a page table?

## 20. Practical Linux Commands

Use these commands to connect OS theory with real system behaviour.

### View running processes

```bash
ps aux
```

Displays running processes and information such as PID, CPU usage and memory usage.

### View processes in real time

```bash
top
```

Displays live process and system resource information.

### View process hierarchy

```bash
pstree -p
```

Displays processes in a parent-child hierarchy, including PIDs.

### View a specific process

```bash
ps -p 1234 -o pid,ppid,stat,comm
```

Replace `1234` with an actual process ID.

### View process status

```bash
cat /proc/1234/status
```

On Linux, this displays information about the selected process.

---

# Learning Progress

**Module 2 – Process Management and Scheduling**

- [x] Lecture 1 – What is a Process?

**Note:** The video title mentioned scheduling algorithms, but today's notes cover the process concepts from the lecture. Mark the scheduling algorithms topic complete only after studying its actual content.

**Learning takeaway:**

A process is an executing instance of a program. The operating system manages its lifecycle, memory, execution state, CPU scheduling, I/O and security information. The PCB acts as an important record that helps the OS manage and switch between processes.

# ==================================