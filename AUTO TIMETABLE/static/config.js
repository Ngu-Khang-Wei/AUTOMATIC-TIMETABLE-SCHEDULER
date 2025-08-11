const configureTaskButton = document.querySelector("#button-task");
const configureScheduleButton = document.querySelector("#button-timetable");
const submitButton = document.querySelector("#button-submit");
const taskContainer = document.querySelector("#task-container");
const formContainer = document.querySelector("#form-container");
const scheduleContainer = document.querySelector("#schedule-container")
const timetableContainer = document.querySelector(".timetable-div")
const backButton = document.querySelector("#button-back");
const backButton2 = document.querySelector("#button-back2");
const scheduleButton = document.querySelector("#button-schedule");
const hoursButton = document.querySelector(".hours")
const addButton = document.querySelector("#button-add");
const taskRow = document.querySelector("#task-row");
const nextWeekButton = document.querySelector("#button-next-week");
const prevWeekButton = document.querySelector("#button-prev-week");
const dateDisplay = document.querySelector("#date-display")
const dayMap = {
    0 : "Sun",
    1 : "Mon",
    2 : "Tue",
    3 : "Wed",
    4 : "Thu",
    5 : "Fri",
    6 : "Sat",
};
const date = new Date();
date.setHours(0);
// let firstDay = new Date(date.getTime() - (date.getDay() - 1) * 24 * 60 * 60 * 1000);
const dateStore = [new Date(date.getTime() - (date.getDay() - 1) * 24 * 60 * 60 * 1000)];
console.log(dateStore);
let dateID = 0;
let previousRow = document.getElementsByTagName("li")[0];
let taskID = 1;

hoursButton.addEventListener("keydown", event => {
  event.preventDefault();
})

configureScheduleButton.addEventListener("click", event => {
    formContainer.style.display = "none";
    scheduleContainer.style.display = "flex";
})

nextWeekButton.addEventListener("click", event => {
    dateID++
    if (dateID >= dateStore.length){
        dateStore.push(getNextWeek());
    }
    // console.log(dateStore);
    dateDisplay.value = getFormattedDate(dateStore[dateID]);
})

prevWeekButton.addEventListener("click", event => {
    if (dateID > 0){
        dateID--;
    }

    if (dateID == 0){
        dateDisplay.value = "Current Week";
    }else{
        dateDisplay.value = getFormattedDate(dateStore[dateID]);
    }
})

scheduleButton.addEventListener("click", event => {
    scheduleContainer.style.display = "none";
    timetableContainer.style.display = "flex";
})


configureTaskButton.addEventListener("click", event => {
    formContainer.style.display = "none";
    taskContainer.style.display = "flex";
    backButton.style.display = "block";
})

backButton.addEventListener("click", event => {
    const tasks = document.querySelectorAll("li");  
    // console.log(`The task names are ${tasks}`);
    for (let task of tasks){
      if (task.querySelector("input[type='text']").value == ""){
        window.alert("Please name all tasks");
        return;
      }
    }
    formContainer.style.display = "flex";
    taskContainer.style.display = "none";
    backButton.style.display = "none";
})

backButton2.addEventListener("click", event => {
    formContainer.style.display = "flex";
    scheduleContainer.style.display = "none";
})


addButton.addEventListener("click", event => {
    li = createTaskRow();
    taskRow.appendChild(li);
})

function createTaskRow(){
    const li = document.createElement('li');
    const label = document.createElement('label')
    const textInput = document.createElement('input');
    const numberInput = document.createElement('input');
    const ID = taskID++;

    label.htmlFor = `task-${ID}`;
    label.textContent = `▷ Task:`;
    textInput.type = 'text';
    textInput.id = `task-${ID}`;
    numberInput.type = 'number';
    numberInput.className = 'hours';
    numberInput.min = 0.25;
    numberInput.value = 1;
    numberInput.step = 0.25;

    previousRow.removeChild(addButton)
    li.append(label, textInput, numberInput, addButton);
    previousRow = li;
    return li;
}

// function getNextWeek(){
//     console.log(`${firstDay.getDate()}/${firstDay.getMonth() + 1}/${firstDay.getFullYear()} (${dayMap[firstDay.getDay()]})`);
//     console.log(`${lastDay.getDate()}/${lastDay.getMonth() + 1}/${lastDay.getFullYear()} (${dayMap[lastDay.getDay()]})`);
//     console.log("\n\n")
//     firstDay = new Date(firstDay.getTime() + 7  * 24 * 60 * 60 * 1000);
//     lastDay = new Date(lastDay.getTime() + 7  * 24 * 60 * 60 * 1000);
// }

function getNextWeek(){
    firstDay = new Date(dateStore[dateStore.length - 1].getTime() + 7  * 24 * 60 * 60 * 1000);
    return firstDay
}

function getFormattedDate(firstDay){
    firstDayFormatted = `${firstDay.getDate()}/${firstDay.getMonth() + 1}/${firstDay.getFullYear()}`
    lastDay = new Date(firstDay.getTime() + 6 * 24 * 60 * 60 * 1000);
    lastDayFormatted = `${lastDay.getDate()}/${lastDay.getMonth() + 1}/${lastDay.getFullYear()}`
    return `${firstDayFormatted} ➡ ${lastDayFormatted}`
}

// ---------------------------------------------------------------------------------------------------------------------------------

const timetableList = [];
const states = Array.from({ length: 7 }, () => false);
const start = Array.from({ length: 7 }, () => null)
timetableList.push(document.querySelector(".timetable-div #Mon0"));
timetableList.push(document.querySelector(".timetable-div #Tue1"));
timetableList.push(document.querySelector(".timetable-div #Wed2"));
timetableList.push(document.querySelector(".timetable-div #Thu3"));
timetableList.push(document.querySelector(".timetable-div #Fri4"));
timetableList.push(document.querySelector(".timetable-div #Sat5"));
timetableList.push(document.querySelector(".timetable-div #Sun6"));
const nextDayButton = document.querySelector("#button-next-day");
const prevDayButton = document.querySelector("#button-prev-day");
const doneButton = document.querySelector("#button-done");
let currentDay = 0;

nextDayButton.addEventListener("click", event => {
    timetableList[currentDay].style.display = "none";
    currentDay = (currentDay + 1) % timetableList.length;
    timetableList[currentDay].style.display = "block";
})

prevDayButton.addEventListener("click", event => {
    timetableList[currentDay].style.display = "none";
    if (currentDay === 0){
        currentDay = timetableList.length - 1;
    }else{
        currentDay = currentDay - 1;
    }
    timetableList[currentDay].style.display = "block";
})


// let mon_state = false
// let mon_start = null
// const end_to_start = {}

for (let timetable of timetableList){
    timetable.addEventListener("click", function(event) {
        id = Number(timetable.id[3]);
        classNumber = Number(event.target.className.split(" ")[0])
        // console.log(`classNumber is ${classNumber}`)
      if (states[id] && Number(classNumber) < Number(start[id])){
        return;
      }
      let class_name = (states[id]) ? "clicked-end" : "clicked-start"
    //   const tiles = document.getElementsByTagName("td")
      const tiles = document.querySelectorAll(`#${timetable.id} td`);
      
      if (event.target.tagName === "TD" && !event.target.classList.contains("clicked-start") &&
      !event.target.classList.contains("clicked-end")) {
        event.target.classList.add(class_name)
        if (!states[id]){
          start[id] = classNumber
        } else {
    
          to_be_highlighted = get_interval_add(timetable.id, start[id], classNumber)
          if (to_be_highlighted){
            to_be_highlighted.forEach(element => {
              element.classList.remove("clicked-end")
              element.classList.add("clicked-start")
            });
          }
    
          if (!(Number(classNumber) >= tiles.length) && tiles[Number(classNumber)].classList.contains("clicked-start")){
            event.target.classList.remove("clicked-end")
            event.target.classList.add("clicked-start")
          }
          
          if (start[id] && !(Number(start[id]) - 2 < 0) && tiles[Number(start[id]) - 2].classList.contains("clicked-end")){
            tiles[Number(start[id]) - 2].classList.remove("clicked-end")
            tiles[Number(start[id]) - 2].classList.add("clicked-start")
          }
          
        }
        states[id] = !states[id]            
      }
      else{
        if (event.target.classList.contains("clicked-end")){
          remove_interval(timetable.id, classNumber);
          states[id] = false;
        }else{
            if (Number(classNumber) === Number(start[id]) && states[id]){
                states[id] = false;
                start[id] = null;
                event.target.classList.remove("clicked-start");
          }
        }
      }
    });
}

function get_interval_add(id, start, end) {
  if (Number(end) - Number(start) > 1){
    let tiles = Array.from( document.querySelectorAll(`#${id} td`))
    let value = tiles.slice(Number(start), Number(end) - 1);
    // console.log(`The interval is ${value.length}`)
    return value;
    // return tiles.slice(Number(start), Number(end) - 1)
  }else{
    return null
  }
}

function remove_interval(id, end){
  let tiles =  document.querySelectorAll(`#${id} td`);
  let current_index = Number(end) - 1;
  tiles[current_index].classList.remove("clicked-end");
  while (current_index > 0 && tiles[current_index - 1].classList.contains("clicked-start")){
    current_index--;
    tiles[current_index].classList.remove("clicked-start")
  }
}

// submit_button.addEventListener("click", event => {
//   const tiles = document.getElementsByTagName("td");
//   let start = null;
//   let time_slot = [];
//   let all_schedule = [];

//   for (let tile of tiles){
//     if (tile.classList.contains("clicked-start")){
//       if (!start){
//         start = tile.id;
//       }
//     }else if(tile.classList.contains("clicked-end")){
//       const start_time = Number(start) * 15 - 15;
//       const end_time = Number(tile.id) * 15;
//       time_slot.push(String(Math.floor(start_time / 60)).padStart(2, "0") + ":" + String(start_time % 60).padEnd(2, "0"));
//       time_slot.push(String(Math.floor(end_time / 60)).padStart(2, "0") + ":" + String(end_time % 60).padEnd(2, "0"));
//       all_schedule.push(time_slot);
//       time_slot = [];
//       start = null;
//     }
//   }

//   all_schedule.forEach(slot => {
//     console.log(slot);
//   })
// })

doneButton.addEventListener("click", event => {
    timetableList[currentDay].style.display = "none";
    timetableList[0].style.display = "block";
    timetableContainer.style.display = "none";
    scheduleContainer.style.display = "flex";
    currentDay = 0;
})


// ---------------------------------------------------------------------------------------------------------------------------------


submitButton.addEventListener("click", event => {
  // const firstDate = `${dateStore[dateID].getDate()}/${dateStore[dateID].getMonth() + 1}/${dateStore[dateID].getFullYear()}`
  const taskList = [];
  // const firstDate = `${dateStore[dateID].getFullYear()}-${String(dateStore[dateID].getMonth() + 1).padStart(2, "0")}-${String(dateStore[dateID].getDate()).padStart(2, "0")}`;
  const firstDate = [dateStore[dateID].getFullYear(), dateStore[dateID].getMonth() + 1, dateStore[dateID].getDate()];
  const intervalList = [];
  const tasks = document.querySelectorAll("li");
  const timetables = document.querySelectorAll(".timetable");

  for (let task of tasks){
    // console.log(`The task is ${task}`)
    const tempList = [];
    const textInput = task.querySelector("input[type='text']").value;
    const numberInput = task.querySelector("input[type='number']").value;
    if (textInput !== ""){
      tempList.push(textInput);
      tempList.push(numberInput);
      taskList.push(tempList)
    }
  }

  for (let timetable of timetables){
    const tiles = timetable.querySelectorAll("td");
    // console.log(`Length of tiles is ${tiles.length}`)
    let start = null;
    let time_slot = [];
  
    for (let tile of tiles){
      if (tile.classList.contains("clicked-start")){
        if (!start){
          start = tile.className.split(" ")[0];
        }
      }else if(tile.classList.contains("clicked-end")){
        const start_time = Number(start) * 15 - 15;
        const end_time = Number(tile.className.split(" ")[0]) * 15;
        // const difference = end_time - start_time;
        // const duration = Math.floor(difference / 60) + (difference % 60) / 60
        // console.log(`The difference between end time and start time is ${duration}`)
        time_slot.push(timetable.id.slice(0, 3));
        time_slot.push(String(Math.floor(start_time / 60)).padStart(2, "0") + ":" + String(start_time % 60).padEnd(2, "0"));
        time_slot.push(String(Math.floor(end_time / 60)).padStart(2, "0") + ":" + String(end_time % 60).padEnd(2, "0"));
        intervalList.push(time_slot);
        time_slot = [];
        start = null;
      }
    }

  }

  if (taskList.length == 0){
    window.alert("Please enter at least one task")
  } else if (intervalList.length == 0) {
    window.alert("Please set a time interval")
  }

  console.log(`the first date is ${firstDate}`);
  // console.log(taskList);
  // console.log(intervalList);

  result = {
    firstDate : firstDate,
    taskList : taskList,
    intervalList : intervalList
  };

  fetch('/allocate', {
    method : 'POST',
    headers : {
      'Content-Type' : 'application/json'
    },
    body : JSON.stringify(result)
  })
  .then(response => response.json())
  .then(data => {
    if (data.success) {
      alert("Success!");
    } else {
      alert(data.message);
    }
  })
  .catch(error => {
    console.error("Error:", error);
    alert("Something went wrong.");
  });
})









