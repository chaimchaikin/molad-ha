"""Binary sensor platform for Molad."""

import logging
from typing import Any

from homeassistant.components.binary_sensor import (
    ENTITY_ID_FORMAT,
    BinarySensorEntity,
)
from homeassistant.helpers.entity import async_generate_entity_id
from homeassistant.util import dt as dt_util

from molad.helper import MoladHelper

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: Any,
    config: Any,  # noqa: ARG001
    async_add_entities: Any,
    discovery_info: Any = None,  # noqa: ARG001
) -> None:
    """Set up the Molad binary sensor platform."""
    if None in (hass.config.latitude, hass.config.longitude, hass.config.time_zone):
        _LOGGER.error(
            "Latitude or Longitude or TimeZone are not set in Home Assistant config"
        )
        return

    entities = [
        CanSayKiddushLevanaBinarySensor(hass),
    ]

    async_add_entities(entities, update_before_add=False)


class CanSayKiddushLevanaBinarySensor(BinarySensorEntity):
    """Binary sensor indicating whether Kiddush Levana can currently be recited."""

    def __init__(self, hass: Any) -> None:
        """Initialize the binary sensor."""
        self.entity_id = async_generate_entity_id(
            ENTITY_ID_FORMAT,
            "can_say_kiddush_levana",
            hass=hass,
        )
        self._attr_is_on = None
        self._attributes: dict[str, Any] = {}
        self.config = hass.config
        self.molad = MoladHelper(self.config)

        self.update_sensor()

    async def async_update(self) -> None:
        """Update the binary sensor."""
        self.update_sensor()

    def update_sensor(self) -> None:
        """Recalculate Kiddush Levana status and window."""
        now = dt_util.now()
        kl = self.molad.get_kiddush_levana(now)

        self._attr_is_on = kl.can_say
        self._attributes = {
            "earliest": kl.earliest.isoformat(),
            "latest": kl.latest.isoformat(),
            "month_name": kl.month,
        }

        _LOGGER.info("Can Say Kiddush Levana Updated")

    @property
    def should_poll(self) -> bool:
        """Return true if the device should be polled for state updates."""
        return True

    @property
    def name(self) -> str:
        """Return the name of the binary sensor."""
        return "Can Say Kiddush Levana"

    @property
    def icon(self) -> str:
        """Icon to use in the frontend."""
        return "mdi:moon-waxing-crescent"

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return the state attributes."""
        return self._attributes
