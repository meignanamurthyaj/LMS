// ==========================================
// 1. FORM SUBMISSIONS & VALIDATION
// ==========================================
document.addEventListener("DOMContentLoaded", () => {
    
    // Employee Registration Form
    const employeeForm = document.getElementById("employeeForm");
    if(employeeForm){
        employeeForm.addEventListener("submit", async(e)=>{
            e.preventDefault();
            const data = {
                Employee_ID: parseInt(document.getElementById("Employee_ID").value),
                Employee_Name: document.getElementById("Employee_Name").value,
                Email: document.getElementById("Email").value,
                Department: document.getElementById("Department").value,
                Joining_Date: document.getElementById("Joining_Date").value
            };
            const response = await fetch("/employee",{
                method:"POST",
                headers:{"Content-Type":"application/json"},
                body:JSON.stringify(data)
            });
            document.getElementById("message").innerHTML = response.ok ? "Employee Added Successfully" : "Error";
        });
    }

    // Leave Application Form (WITH VALIDATION)
    const leaveForm = document.getElementById("leaveForm");
    if(leaveForm){
        leaveForm.addEventListener("submit", async(e)=>{
            e.preventDefault();
            
            const startDate = document.getElementById("Start_Date").value;
            const endDate = document.getElementById("End_Date").value;

            // VALIDATION: End date cannot be before start date
            if (new Date(endDate) < new Date(startDate)) {
                alert("Validation Error: End Date cannot be earlier than Start Date.");
                return; // Stops submission
            }

            const data = {
                Employee_ID: parseInt(document.getElementById("Employee_ID").value),
                Leave_Type: document.getElementById("Leave_Type").value,
                Start_Date: startDate,
                End_Date: endDate,
                Reason: document.getElementById("Reason").value
            };
            const response = await fetch("/leave",{
                method:"POST",
                headers:{"Content-Type":"application/json"},
                body:JSON.stringify(data)
            });
            document.getElementById("leaveMessage").innerHTML = response.ok ? "Leave Applied Successfully" : "Error";
        });
    }
});

// ==========================================
// 2. EMPLOYEE DASHBOARD FUNCTIONS
// ==========================================
async function loadEmployees(){
    const response = await fetch("/employees");
    const employees = await response.json();
    let rows = "";
    employees.forEach(emp => {
        rows += `<tr><td>${emp.Employee_ID}</td><td>${emp.Employee_Name}</td><td>${emp.Email}</td><td>${emp.Department}</td></tr>`;
    });
    
    const tableBody = document.querySelector("#employeeTable tbody");
    if(tableBody) tableBody.innerHTML = rows;
}

async function loadMyLeaves() {
    const empId = document.getElementById("searchEmpId").value;
    if (!empId) {
        alert("Please enter your Employee ID to check leave status.");
        return;
    }
    const response = await fetch("/leave_requests");
    const leaves = await response.json();
    
    // Filter leaves for this specific employee
    const myLeaves = leaves.filter(leave => leave.Employee_ID == empId);
    let rows = "";
    myLeaves.forEach(leave => {
        let statusColor = leave.Status === 'Approved' ? 'green' : (leave.Status === 'Rejected' ? 'red' : 'orange');
        rows += `<tr><td>${leave.Leave_ID}</td><td>${leave.Leave_Type}</td><td>${leave.Start_Date}</td><td>${leave.End_Date}</td><td>${leave.Reason}</td><td style="color: ${statusColor}; font-weight: bold;">${leave.Status}</td></tr>`;
    });
    if (rows === "") rows = `<tr><td colspan="6">No leave requests found for this ID.</td></tr>`;
    
    const tableBody = document.querySelector("#myLeaveTable tbody");
    if(tableBody) tableBody.innerHTML = rows;
}

// ==========================================
// 3. ADMIN DASHBOARD FUNCTIONS
// ==========================================
async function loadStats() {
    const response = await fetch("/dashboard_stats");
    if (response.ok) {
        const stats = await response.json();
        document.getElementById("totalEmp").innerText = stats.total_employees;
        document.getElementById("totalLeaves").innerText = stats.total_leave_requests;
        document.getElementById("approvedLeaves").innerText = stats.approved_leaves;
        document.getElementById("rejectedLeaves").innerText = stats.rejected_leaves;
        document.getElementById("pendingLeaves").innerText = stats.pending_leaves;
    }
}

async function loadLeaves(){
    loadStats(); // Loads stats alongside the table
    
    const response = await fetch("/leave_requests");
    const leaves = await response.json();
    let rows = "";
    leaves.forEach(leave => {
        rows += `
        <tr>
            <td>${leave.Leave_ID}</td>
            <td>${leave.Employee_ID}</td>
            <td>${leave.Leave_Type}</td>
            <td>${leave.Status}</td>
            <td>
                <button onclick="approveLeave(${leave.Leave_ID})">Approve</button>
                <button onclick="rejectLeave(${leave.Leave_ID})">Reject</button>
            </td>
        </tr>`;
    });
    
    const tableBody = document.querySelector("#leaveTable tbody");
    if(tableBody) tableBody.innerHTML = rows;
}

async function approveLeave(id){
    await fetch(`/approve_leave/${id}`, { method:"PUT" });
    loadLeaves(); // Refresh table
}

async function rejectLeave(id){
    await fetch(`/reject_leave/${id}`, { method:"PUT" });
    loadLeaves(); // Refresh table
}