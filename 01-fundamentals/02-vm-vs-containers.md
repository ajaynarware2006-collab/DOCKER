# Lesson 02: Virtual Machines vs Docker Containers

## 1. What is a Virtual Machine?

A Virtual Machine (VM) is a software-based computer that runs an operating system inside another physical computer.

It uses virtualization technology to create virtual hardware.

Example:

Our laptop has Windows 11 installed, but we want to run Ubuntu Linux.

We can use software such as:
- VirtualBox
- VMware

This allows us to run Ubuntu inside Windows.

## 2. How Does a Virtual Machine Work?

A Virtual Machine generally contains:

1. Host Hardware
2. Host Operating System
3. Hypervisor
4. Guest Operating System
5. Applications

### What is a Hypervisor?

A Hypervisor is software that creates and manages Virtual Machines.

It allocates resources such as CPU, RAM, and storage to VMs.

Examples:
- VirtualBox
- VMware ESXi
- Microsoft Hyper-V

## 3. What is a Docker Container?

A Docker Container is an isolated environment used to run an application and its dependencies.

Unlike a traditional Virtual Machine, a container does not require a complete guest operating system.

Containers generally share the host operating system kernel.

This makes containers relatively lightweight.

## 4. How Does Docker Work on Windows?

Docker Desktop on Windows can use WSL2 to provide a Linux environment.

Docker Linux containers run inside this Linux environment.

Important:

Docker containers share the Linux kernel provided by the Linux environment, not the Windows kernel.

## 5. Virtual Machine vs Docker Container

| Feature | Virtual Machine | Docker Container |
|---|---|---|
| Operating System | Complete Guest OS | Shares host kernel |
| Size | Generally larger | Generally smaller |
| Startup | Generally slower | Generally faster |
| Resource Usage | Generally higher | Generally lower |
| Isolation | Hardware virtualization | OS-level isolation |
| Usage | Running different OS environments | Running applications |

## 6. Real-world Example

Suppose a company has three services:

1. FastAPI Backend
2. PostgreSQL Database
3. Redis Cache

Using Docker, the company can run these services in separate containers.

Example:

- Container 1: FastAPI
- Container 2: PostgreSQL
- Container 3: Redis

Each container has its own isolated application environment.

## 7. Advantages of Docker Containers

- Lightweight
- Portable
- Fast startup
- Application isolation
- Efficient resource usage
- Easy deployment

## 8. Important Limitations

Docker containers are not automatically more secure than Virtual Machines.

Both technologies provide isolation, but they use different approaches.

Containers share the host kernel, so container security and configuration are important.

## 9. Summary

Virtual Machines virtualize hardware and generally run complete guest operating systems.

Docker Containers provide application-level isolation while sharing the host kernel.

Docker is particularly useful for modern application development and deployment.

## What I Learned

- What is a Virtual Machine?
- What is a Hypervisor?
- What is a Docker Container?
- Difference between VMs and Containers.
- How Docker works on Windows using WSL2.
- Why containers are lightweight.