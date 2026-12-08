let dataFiltered = [...iconData];

let viewSubIcons    = false
let pageCurrent     = 1;
const itemsPerPage  = 143;
const iconFolder    = "content/icons/";
const subIconFolder = "content/subicons/";

const mainContent        = document.getElementById('main-content');
const iconSwitch         = document.getElementById('icon-switch-button');
const searchInput        = document.getElementById('icon-search-input');
const iconGrid           = document.getElementById('icon-grid');
const paginationControls = document.getElementById('pagination-controls');

function updateDisplay()
{
	iconGrid.innerHTML = '';
	const data       = dataFiltered
	const startIndex = (pageCurrent - 1) * itemsPerPage;
	const endIndex   = startIndex + itemsPerPage;
	const pageItems  = data.slice(startIndex, endIndex);

	if (pageItems.length === 0)
	{
		iconGrid.innerHTML = `<p class="center" style="grid-column: 1/-1; font-size: larger">No icons found</p>`;
		return;
	}

	if(!viewSubIcons)
	{
		pageItems.forEach(icon => {
			const isGiant = icon.name.startsWith("tank") || icon.name.startsWith("blimp") || icon.name.includes("giant") || icon.name.includes("boss");
			const isCrit  = icon.name.includes("crit");
			const vmtName = `leaderboard_class_${icon.name}.vmt`;
			const vtfName = `leaderboard_class_${icon.base}.vtf`;
			const pngName = `leaderboard_class_${icon.base}.png`;

			const gridItem = document.createElement('div');
			gridItem.className = `grid-item${isGiant ? " grid-item-giant" : ""}${isCrit ? " grid-item-crit" : ""}`;

			const tooltipLower = icon.author.length > 0 ? `\n<span class="tooltip tooltip-lower panel unselectable"><img class="artist-icon unselectable" alt="A" src="content/icon_artist.svg" draggable="false" loading="lazy"> ${icon.author}</span>` : ""
			gridItem.innerHTML = `
				<img class="grid-icon" src="${iconFolder}png/${pngName}" loading="lazy" onerror="this.onerror=null;this.src='content/debugempty.png';">
				<div class="grid-overlay">
					<span class="tooltip tooltip-upper panel unselectable">${icon.name}</span>${tooltipLower}
					<a href="${iconFolder}${vmtName}" download onclick="window.open('${iconFolder}${vtfName}');" class="download-button" title="Download Icon Files">
						<img class="download-icon" alt="🡇" src="content/icon_download.svg" draggable="false" loading="lazy">
					</a>
				</div>
			`;

			iconGrid.appendChild(gridItem);
		});
	}
	else
	{
		pageItems.forEach(icon => {
			const pngName = `${icon.name}.png`;

			const gridItem = document.createElement('div');
			gridItem.className = "grid-item";

			const tooltipLower = icon.author.length > 0 ? `\n<span class="tooltip tooltip-lower panel unselectable"><img class="artist-icon unselectable" alt="A" src="content/icon_artist.svg" draggable="false" loading="lazy"> ${icon.author}</span>` : ""
			gridItem.innerHTML = `
				<img class="grid-icon" src="${subIconFolder}${pngName}" alt="${icon.name}" loading="lazy" onerror="this.onerror=null;this.src='content/debugempty.png';">
				<div class="grid-overlay">
					<span class="tooltip tooltip-upper panel unselectable">${icon.name}</span>${tooltipLower}
					<a href="${subIconFolder}${pngName}" download class="download-button" title="Download SubIcon File">
						<img class="download-icon" alt="🡇" src="content/icon_download.svg" draggable="false" loading="lazy">
					</a>
				</div>
			`;

			iconGrid.appendChild(gridItem);
		});
	}

	paginationControls.innerHTML = '';
	const totalPages = Math.ceil(data.length / itemsPerPage);
	if (totalPages <= 1) return;

	const scrollToTop = () => mainContent.scrollIntoView();
	const changePage  = (page) => { pageCurrent = page; scrollToTop(); updateDisplay(); };

	const createPaginationButton = (text, page, isDisabled = false, isActive = false) => {
		const button = document.createElement('button');
		button.innerHTML = text;
		button.className = 'pagination-button font-tf2build';
		if (isDisabled) button.disabled = true;
		if (isActive) button.classList.add('active');
		if (page) button.addEventListener('click', () => changePage(page));
		return button;
	};

	const buttonContainer = document.createElement('div');
	buttonContainer.className = 'center-align';
	paginationControls.appendChild(buttonContainer);

	buttonContainer.appendChild(createPaginationButton('<<', pageCurrent - 1, pageCurrent === 1));

	const siblingCount = 2;
	let lastPageRendered = 0;

	for (let i = 1; i <= totalPages; i++) {
		const inRange = i >= pageCurrent - siblingCount && i <= pageCurrent + siblingCount;
		if (i === 1 || i === totalPages || inRange) {
			if (i > lastPageRendered + 1) buttonContainer.appendChild(createPaginationButton('...', null, true));
			buttonContainer.appendChild(createPaginationButton(i, i, false, i === pageCurrent));
			lastPageRendered = i;
		}
	}

	buttonContainer.appendChild(createPaginationButton('>>', pageCurrent + 1, pageCurrent === totalPages));
}

function iconsFilter()
{

}

function searchHandle()
{
	const searchQueries      = searchInput.value.toLowerCase().split(" ");
	const searchQueriesTotal = searchQueries.length

	data         = viewSubIcons ? subIconData : iconData
	dataFiltered = data.filter(icon => {
		let matchedQueries = 0
		searchQueries.forEach(query => {
			if (icon.name.includes(query) || icon.tags.includes(query))
				matchedQueries++
		});
		return matchedQueries == searchQueriesTotal
	});

	pageCurrent = 1;
	updateDisplay();
}
searchInput.addEventListener('input', searchHandle);

function iconSwitchHandle()
{
	viewSubIcons = !viewSubIcons
	iconSwitch.innerHTML = viewSubIcons ? "<< BACK" : "SUBICONS";

	searchInput.value = ""
	searchHandle();
}
iconSwitch.addEventListener('click', iconSwitchHandle);

updateDisplay();