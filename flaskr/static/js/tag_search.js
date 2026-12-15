
allTags = [
    {
        name: "wow1",
        id: 1
    },
    {
        name: "wow2",
        id: 2
    },
    {
        name: "wow3",
        id: 3
    },
    {
        name: "wow4",
        id: 4
    },
    {
        name: "wow5",
        id: 5
    },
    {
        name: "wow6",
        id: 6
    },
    {
        name: "wow7",
        id: 7
    },
]

usedTags = []

function createTagDiv(tag){
    tagDiv = document.createElement("div")
    tagDiv.addEventListener("click", removeTag)
    tagDiv.setAttribute("data-tagid", tag.id)
    tagDiv.classList.add("tag-brick")
        
        tagSpan = document.createElement("span")
        tagSpan.innerHTML = tag.name
    
        tagInput = document.createElement("input")
        tagInput.type = "hidden";
        tagInput.name = "tags";
        tagInput.value = tag.id;

    tagDiv.appendChild(tagSpan)
    tagDiv.appendChild(tagInput)

    return tagDiv
}


function searchTags(query){
    tags = allTags.filter( tag => {
        return tag.name.includes(query) && usedTags.indexOf(tag) == -1
    })

    return tags
}


function setupSearch(){
    resultList = document.getElementById("tag-search-results")
    searchBar = document.getElementById("tag-search")
    tagsDiv = document.getElementById("selected-tags")
    
    searchBar.addEventListener("focus", renderOnSearch)
    searchBar.addEventListener("blur", hideSearchRender)
    searchBar.addEventListener("keyup", renderOnSearch)
    hideSearchRender()
}


function renderUsedTags(){
    tagsDiv = document.getElementById("selected-tags")
    tagsDiv.innerHTML = ""
    usedTags.forEach(tag => {
        tagDiv = createTagDiv(tag)
        tagsDiv.appendChild(tagDiv)
    
    })
}


function addTag(event){
    let tagId = event.target.dataset.tagid
    let tag = allTags.filter(tag => tag.id == tagId)[0]
    usedTags.push(tag)
    renderUsedTags()
}

function removeTag(event){
    let tagId = event.target.dataset.tagid
    usedTags = usedTags.filter(tag => tag.id != tagId)
    renderUsedTags()
}


function hideSearchRender(){
    resultList.setAttribute("hidden", true)
}


function renderOnSearch(){
    resultList.removeAttribute("hidden")
    resultList.innerHTML = ""

    let searchQuery = document.getElementById("tag-search").value.toLocaleLowerCase()

    let filtered_tags = searchTags(searchQuery)
    
    if (filtered_tags.length == 0){
        hideSearchRender()
    }

    filtered_tags.forEach( tag => {
        let li = document.createElement("li")
        li.innerHTML = tag.name
        li.addEventListener("mousedown", addTag)
        li.setAttribute("data-tagid", tag.id)
        li.classList.add("search-result")
        resultList.appendChild(li)
    })

}



setupSearch()

